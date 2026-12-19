---
title: Bootstrapping
date: 2026-12-19
category: software-engineering
---

> Ravna  had  known  that  "jumpstarting"  technology  must be  a  topic  in  the  ship's  library.
> It  turned  out  the  subject  was a  major  academic  specialty.
> Besides  ten  thousand  case studies,
> there  were  customizing  programs  and  lots  of  very dull-looking  theory.
>
> — Vernor Vinge, *A Fire Upon the Deep*

A lot of video games have tech trees:
you start with A and B,
and can then "invent" C or D next.
Once you have them,
you can move on to E, F, or G.
I started wondering yesterday what the equivalent would be for programming.
Suppose you find yourself sitting in front of a computer that has:

1.  A keyboard, a screen, RAM, a CPU, and an SSD for permanent storage.
    (It also has a mouse and a network connection,
    but you don't have any software for those yet.)
1.  A full-screen plain text editor like Notepad or Nano.
1.  An interpreter for a Lua-sized language
    (integers, floats, strings, lists, hashes, loops, conditionals, and first-class functions).
    The interpreter can be embedded in the editor or vice versa.
1.  A standard library that consists of "write to a named file",
    "read from a named file",
    "delete file",
    "list files",
    and a few primitives for drawing on the screen.

What do you build next, in what order, and why?
My tentative list is:

1.  A *module loader* so that scripts can load shared code.

1.  A *test runner* so that I can tell if I'm making progress or not.

1.  A *command shell*:
    by this point, I'm pretty sure I'm tired of doing everything with function calls inside the REPL.

1.  A better *I/O library*,
    because by this point I want more than just "read all bytes".
    ([This post][io-for-sd] has details.)

1.  *Diff* on top of that, because it's a pre-requisite for:

1.  *Version control*, because I hate losing work.

1.  A *hierarchical file system*, because I hate not being able to find things.

1.  A *regular expression library*.
    I've undoubtedly built other libraries by this point,
    but this one is big enough to be worth mentioning,
    in part because it's needed for:

1.  A *text search engine*,
    because I won't always remember where I put things.

1.  A *network stack* so that I can talk to people, publish or back up my work, and so on.

1.  A *mouse driver*, so that I can build…

1.  …a *window manager*.
    I programmed pretty well for a decade before I had a mouse and windows,
    but they *are* pretty handy.

I'm surprised a few things didn't make this bootstrapping list.
In particular,
I use a symbolic debugger all the time,
but I can build everything else on this list with `print` statements.
I also use code formatting and linting tools,
a build manager,
a document compiler (a.k.a. static site generator),
and an email client,
but at this point everything becomes parallel development branches.

So:
what's on your list?

[io-for-sd]: @root/2026/09/20/io-for-sd/
