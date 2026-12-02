use std::collections::HashMap;

fn dist(sequence: &str, program: &String) -> Option<i32> {
    let (mut total, mut cursor ) = (0, 0);
    for next_waypoint in program.chars() {
        let n_cursor = sequence.find(next_waypoint)? as i32;
        let delta = sequence.len() as i32 - (cursor - n_cursor).rem_euclid(6);
        cursor = n_cursor;
        total += delta
    };
    return Some(total)
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let sequence = "roygbv";
    let program = std::fs::read_to_string("day02/input")?;
    // println!("{}", dist(sequence, &program).unwrap());
    let order = "rvbgyo";
    let rank: HashMap<char, usize> = order
        .chars()
        .enumerate()
        .map(|(i, c)| (c, i))
        .collect();
    // Part 2
    let mut improved_string: Vec<char> = program.chars().collect();
    improved_string.sort_by_key(|c|rank.get(c).copied().unwrap_or(usize::MAX) );
    println!("{}", dist(sequence, &improved_string.iter().collect()).unwrap());
    Ok(())
}
