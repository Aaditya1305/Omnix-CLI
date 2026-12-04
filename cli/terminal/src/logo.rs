use ratatui::{
    style::{Color, Style},
    text::{Line, Span},
};

pub const WIDTH: u16 = 54;
pub const HEIGHT: u16 = (PIXELS.len() / 2) as u16;

// The README's OX artwork sampled at two vertical pixels per terminal cell.
// Dots are transparent and digits index the colors below.
const PIXELS: [&[u8; WIDTH as usize]; 22] = [
    b"......................................................",
    b".........04454220.....................................",
    b".......1556665544310..................................",
    b".....0466666554443221...............11...........11...",
    b"....056666655443322220............11222.........23321.",
    b"...05666654211122222210..........0123322.......23332..",
    b"...4665540.......1222210...........233322....122332...",
    b"..065554..........1222210...........133322..122221....",
    b".045544............122221............133322122221.....",
    b".055442.............12321.............1233222221......",
    b".04333..............12332..............12233221.......",
    b".04433..............13342..............12332221.......",
    b".043331.............23342.............1232222222......",
    b".023332............134441............122221122332.....",
    b"..133321...........244430...........122221..123332....",
    b"..0122221.........333321...........122211....1333221..",
    b"...01222221.....33333320..........12221.......1222210.",
    b"....0122222222343333320..........01221..........2210..",
    b".....01222333333333310.............11............1....",
    b".......0133333333310..................................",
    b".........011222110....................................",
    b"......................................................",
];

const COLORS: [Color; 7] = [
    Color::Rgb(55, 62, 76),
    Color::Rgb(16, 62, 128),
    Color::Rgb(15, 87, 177),
    Color::Rgb(27, 119, 217),
    Color::Rgb(85, 163, 238),
    Color::Rgb(166, 203, 241),
    Color::Rgb(237, 235, 220),
];

pub fn lines(ascii: bool, no_color: bool) -> Vec<Line<'static>> {
    PIXELS
        .chunks_exact(2)
        .map(|pair| {
            let spans: Vec<_> = pair[0]
                .iter()
                .zip(pair[1])
                .map(|(&top, &bottom)| cell(top, bottom, ascii, no_color))
                .collect();
            Line::from(spans)
        })
        .collect()
}

fn cell(top: u8, bottom: u8, ascii: bool, no_color: bool) -> Span<'static> {
    let style = Style::default();
    let color = |pixel: u8| COLORS.get(pixel.wrapping_sub(b'0') as usize).copied();
    let top = color(top);
    let bottom = color(bottom);
    if ascii {
        return Span::raw(match (top, bottom) {
            (Some(_), Some(_)) => "#",
            (Some(_), None) | (None, Some(_)) => "+",
            (None, None) => " ",
        });
    }
    match (top, bottom) {
        (Some(_), Some(_)) if no_color => Span::raw("█"),
        (Some(_), None) if no_color => Span::raw("▀"),
        (None, Some(_)) if no_color => Span::raw("▄"),
        (Some(top), Some(bottom)) => Span::styled("▀", style.fg(top).bg(bottom)),
        (Some(top), None) => Span::styled("▀", style.fg(top)),
        (None, Some(bottom)) => Span::styled("▄", style.fg(bottom)),
        (None, None) => Span::raw(" "),
    }
}
