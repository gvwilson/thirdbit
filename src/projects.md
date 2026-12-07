---
title: "Student Projects"
template: "page"
---
I have always enjoyed supervising undergraduate capstone projects.  If you're
interested in any of these, please [get in touch][email]. If a project is marked
as "Running date-to-date", that means some students are signed up to work on it
then, but there's usually room for more, either then or at some other
time. Please reach out if you have any questions.

<div class="center" markdown="1">
<figure>
<img src="@root/files/2024/csc49x.png" width="75%" alt="map of 200 previous students' birthplaces">
<figcaption>Birthplaces of 200 previous project students</figcaption>
</figure>
</div>

## Tools

Spex {#spex}
:   The [Spex][spex] project (SQLite Packaged Executables) expands on Fareed
    Sakaria's SQLite-As-Executable research to create a new approach to package
    management that radically simplifies software delivery, installation and
    legibility.  By starting from the position that the executable is also a
    database, and can easily be investigated and extended with standard tools,
    Spex proposes to improve the comprehensibility and security of the systems
    we use by eliminating entire classes of complexity and replacing the
    associated tools with tiny and easily understood SQL statements.

A Little Program Verifier {#frml}
:   [Frml][frml] is a formal verifier for a very simple programming language,
    written to teach people how verifiers work. This project will extend both
    the underlying language and the verifier to handle simple concurrency
    features.

An I/O Library for Dafny {#dafny-io}
:   [Dafny][dafny] is widely used for teaching formal verification, but its I/O
    and systems programming libraries offer only the most basic features. This
    project will build [those libraries][dafny-io] and make them available to
	the Dafny community.

Bram Studio {#bram-studio}
:   [Bram][bram] ("Bram runs agents mindfully") is a desktop app that embeds
    Claude Code and Codex in a GUI that provides structured, audited workflows.
    Bram Studio is a screencast editor built as a companion to Bram. At present
    it allows users to edit and annotate videos; this project will extend it so
    that they can create [browsercasts][browsercast] to replay HTML slideshows
    in sync with a voiceover.
    <br>
    *Status: 1 student, Jan-Apr 2027.*

Concept Maps for Lessons {#concept-maps}
:   A [concept map][concept-map] is a diagram showing a mental model, i.e., the
    key concepts and the relationships between them. They are frequently used
	to design and summarize lessons, and deliberately have a looser semantics
	than (for example) entity-relationship diagrams. This project will build
	on the work in [these][concept-maps-1] [two][concept-maps-2] blog posts to
	explore ways of getting LLMs to create, validate, and maintain concept
	maps.
    <br>
    *Status: 1 student, Jan-Apr 2027.*

A Little Program Analyzer {#jorma}
:   [Jorma][jorma] uses a combination of static and dynamic analysis to identify
    the roles of variables using Sajaniemi et al's taxonomy. This project will
    extend the dynamic analysis capabilities and test it on a larger set of
    programs
    <br>
    *Status: 1 student, Apr-Jul 2027.*

A Software Development Simulator {#devsim}
:   I created [asimpy][asimpy] so that I could build simulations of software
    development teams similar to [these ones][curious-duck]. The goal of this
    project is to build those simulations and use them to explore the impact of
    AI tooling on the software lifecycle.
    <br>
    *Status: 4 students, Jan-Apr 2027.*

## Games

Tower Support Game {#tower-support}
:   A [tower defense game][tower-defense] is one in which the player builds
    fixed defenses against incoming waves of attackers. The objective of this
    game is to prototype a simple tower *support* game, in which the player
    builds bridges, first aid stations, and so on to help travelers reach their
    destination.

Stardew Murders {#sdm}
:   A mod that turns [Stardew Valley][stardew] into a murder mystery game.  Grow
    vegetables, then trade them for gossip and clues until you figure out who
    murdered Clint and why.
    <br>
    *Status: 6 students, Jan-Apr 2027.*

## Archive

[This page][ideas] has a few old project ideas.

[asimpy]: https://asimpy.readthedocs.io/
[best-practices]: https://doi.org/10.1371/journal.pbio.1001745
[bram]: https://github.com/judell/bram
[browsercast]: @root/browsercast/
[chart.xkcd]: https://github.com/gvwilson/chart.xkcd/
[concept-map]: @root/ideas/concept-maps/
[concept-maps-1]: @root/2026/11/28/describing-a-lesson/
[concept-maps-2]: @root/2026/11/29/llm-summaries-of-lessons/
[curious-duck]: https://sim.curiousduck.io/
[dafny]: https://dafny.org/
[dafny-io]: @root/2026/09/20/io-for-sd/
[email]: mailto:gvwilson@third-bit.com
[frml]: https://github.com/gvwilson/frml/
[gleam]: https://gleam.run/
[good-enough]: https://doi.org/10.1371/journal.pcbi.1005510
[ideas]: @root/ideas/
[jorma]: https://github.com/gvwilson/jorma
[legible]: @root/2026/11/13/rationalizing-the-command-line/
[sdxpy]: @root/sdxpy/
[spex]: https://github.com/mhoye/spex-main
[stardew]: https://www.stardewvalley.net/
[tower-defense]: https://en.wikipedia.org/wiki/Tower_defense
[unbreak]: @root/unbreak/
[unbreak-complex]: @root/2026/11/10/intermediate-debugging-examples/
[wbe]: https://browser.engineering/
[xkcd]: https://xkcd.com/
