// SPDX-License-Identifier: AGPL-3.0-or-later
// Commercial license available
// © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
// © Code 2020–2026 Miroslav Šotek. All rights reserved.
// ORCID: 0009-0009-3560-0851
// Contact: www.anulum.li | protoscience@anulum.li
// SCPN Theta Pinch Core — native kernels against the reference values

//! Every kernel meets the values that the published equations give with
//! sixty decimal digits, and every threshold decides as it is documented.

use scpn_theta_pinch_native::balance::sharp_boundary_state;
use scpn_theta_pinch_native::end_loss::end_loss_time;
use scpn_theta_pinch_native::stability::{m1_growth_estimate, wall_stabilisation};
use scpn_theta_pinch_native::toroidal_equilibrium::toroidal_equilibrium;

/// Written by `tools/make_physics_reference.py`.
const TABLE: &str = include_str!("physics_reference.txt");

/// Largest distance in steps of binary64: the rounding of the longest formula
/// with room to spare.
const LARGEST_DISTANCE: u64 = 16;

/// Count the binary64 values from one number to the other; both zeros are one.
fn steps_between(one: f64, other: f64) -> u64 {
    let place = |value: f64| {
        let bits = i64::from_ne_bytes(value.to_ne_bytes());
        if bits >= 0 {
            bits
        } else {
            i64::MIN - bits
        }
    };
    place(one).abs_diff(place(other))
}

/// One output of a kernel in the words of the table.
#[derive(Debug, Clone, Copy)]
enum Output {
    Number(f64),
    Flag(bool),
    Count(u64),
}

impl Output {
    /// Compare with one word of the table.
    fn meets(self, expected: &str) -> bool {
        match self {
            Self::Number(value) => {
                let reference: f64 = expected.parse().expect("a number of the table");
                steps_between(value, reference) <= LARGEST_DISTANCE
            }
            Self::Flag(value) => expected == value.to_string(),
            Self::Count(value) => expected == value.to_string(),
        }
    }
}

/// Evaluate the kernel that a line of the table names.
fn evaluate(function: &str, x: &[f64]) -> Vec<Output> {
    use Output::{Count, Flag, Number};
    match function {
        "steps_between" => vec![Count(steps_between(x[0], x[1]))],
        "sharp_boundary_state" => {
            let s = sharp_boundary_state(x[0], x[1], x[2], x[3], x[4]);
            vec![
                Number(s.beta),
                Number(s.ion_temperature_ev),
                Number(s.alfven_speed_m_s),
                Number(s.end_alfven_time_s),
            ]
        }
        "toroidal_equilibrium" => {
            let e = toroidal_equilibrium(x[0], x[1], x[2], x[3], x[4], x[5]);
            vec![
                Number(e.excursion_l1),
                Number(e.excursion_l0),
                Number(e.excursion_product),
                Number(e.required_excursion_product),
                Number(e.balance_ratio),
                Number(e.required_field_ratio_product),
                Number(e.auxiliary_field_ratio),
            ]
        }
        "m1_growth_estimate" => {
            let g = m1_growth_estimate(x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[7]);
            vec![
                Number(g.wall_term),
                Number(g.l1_term),
                Number(g.l0_term),
                Number(g.bracket),
                Number(g.growth_rate_per_s),
                Flag(g.stable),
                Number(g.reduced_growth_rate_per_s),
            ]
        }
        "wall_stabilisation" => {
            let w = wall_stabilisation(x[0], x[1], x[2], x[3]);
            vec![
                Number(w.radius_ratio),
                Number(w.required_radius_ratio),
                Flag(w.stabilised),
            ]
        }
        "end_loss_time" => vec![Number(end_loss_time(x[0], x[1], x[2], x[3], x[4]))],
        other => panic!("the table names an unknown kernel: {other}"),
    }
}

#[test]
fn every_kernel_meets_the_published_equations() {
    let mut lines = 0;
    for line in TABLE.lines().filter(|line| !line.starts_with('#')) {
        let (left, right) = line.split_once(" = ").expect("a line of the table");
        let mut words = left.split(' ');
        let function = words.next().expect("a function");
        let inputs: Vec<f64> = words.map(|word| word.parse().expect("an input")).collect();
        let outputs = evaluate(function, &inputs);
        let expected: Vec<&str> = right.split(' ').collect();
        assert_eq!(outputs.len(), expected.len(), "{line}");
        for (place, (output, word)) in outputs.iter().zip(&expected).enumerate() {
            assert!(output.meets(word), "{line}: output {place} is {output:?}");
        }
        lines += 1;
    }
    assert_eq!(lines, 18);
}

/// The next number above a positive one; `f64::next_up` came with Rust 1.86.
fn above(value: f64) -> f64 {
    f64::from_bits(value.to_bits() + 1)
}

#[test]
fn a_column_without_an_excursion_is_stable() {
    let still = m1_growth_estimate(0.5, 1.0, 1.0, 0.1, 0.2, 0.0, 0.0, 0.1);
    assert_eq!(still.bracket, 0.0);
    assert_eq!(still.growth_rate_per_s, 0.0);
    assert!(still.stable);
}

#[test]
fn a_coil_at_the_required_distance_still_holds_the_plasma() {
    let coil = 0.02370161862924818_f64;
    let wall = wall_stabilisation(0.5, 13.0, 0.01, coil);
    assert_eq!(wall.radius_ratio, wall.required_radius_ratio);
    assert!(wall.stabilised);
    assert!(!wall_stabilisation(0.5, 13.0, 0.01, above(coil)).stabilised);
}
