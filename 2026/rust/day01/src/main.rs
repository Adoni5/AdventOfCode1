use std::{collections::BTreeMap};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let p_input = std::fs::read_to_string("day01/input")?;
    // let x = p_input.split("\n").map(|x| x.parse().unwrap()).co.reduce(|acc, e| acc + e).unwrap_or(0);
    let mut counter: BTreeMap<u32, u32> = BTreeMap::default();
    for n in p_input.split("\n") {
        counter.entry(n.parse().unwrap()).and_modify(|value| *value += 1)
        .or_insert(0);
    }
    let mut entries: Vec<_> = counter.iter().collect();
    entries.sort_by_key(|&(_, value)| std::cmp::Reverse(value));
    let answer: u32 = entries.iter().map(|x| *x.0).take(3).reduce(|acc, e| acc * e).unwrap();
    entries.sort_by_key(|&(_, value)| value);
    let answer_p2: u32 = entries.iter().map(|x| *x.0).take(3).reduce(|acc, e| acc * e).unwrap();

    println!("{:#?}", answer);
    println!("{:#?}", answer_p2);
    Ok(())
}
