<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="Ronak :: Idea -> Proof -> System. Ronak Gupta: Data Science and AI at IIT Madras (final year), CA Final at ICAI, three years building safe AI and data systems at Aj Hindi Daily, teaching maths and computing for free at Shodhsrija Foundation." src="assets/hero-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://ronakgupta.com"><b>ronakgupta.com</b></a>
  &nbsp;&nbsp;/&nbsp;&nbsp;
  <a href="mailto:hello@ronakgupta.com">hello@ronakgupta.com</a>
  &nbsp;&nbsp;/&nbsp;&nbsp;
  <a href="mailto:mronakgupta@gmail.com">mronakgupta@gmail.com</a>
</p>

## Hi, I'm Ronak

I'm a final-year student at **IIT Madras**, where I study Data Science and AI. Alongside that I'm in the final stage of **Chartered Accountancy** with ICAI. So I spend half my time with proofs and types and the other half with balance sheets. More and more, those two halves feel like the same subject.

For the last three years I've worked as a data scientist at **Aj Hindi Daily**, a regional newspaper. I build their AI systems so they behave safely, and I look after the data those systems depend on. That work taught me something no course did: when software touches real people, *probably correct* is not good enough.

## Why Haskell

I see programming as a way of expressing ideas precisely. Haskell is the language where that feels most literally true.

I've been writing it for two years. It started as a course language in college, and it quickly became the way I think. I love how it makes you understand your types before you write a line, how abstraction stops being decoration and becomes the actual design, and how close it sits to mathematics and logic. With Haskell I'm not only writing programs that work. I'm building systems that *mean* something mathematically, and I can show why they're right.

That matters to me most in finance. Here is the kind of guarantee I care about, written in Liquid Haskell:

```haskell
{-@ type Money = {v:Int | v >= 0} @-}

-- You can't withdraw more than the balance.
-- The compiler rejects any call that could overdraw, before the code ever runs.
{-@ withdraw :: balance:Money -> {amt:Money | amt <= balance} -> Money @-}
withdraw :: Int -> Int -> Int
withdraw balance amt = balance - amt
```

No test suite, no runtime check, no "should never happen" comment. The invariant is part of the type, and an SMT solver proves it holds. I believe this is how financial systems should be built, and Haskell makes it practical.

## What I work with

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img alt="Languages: Haskell, Python, C++, Rust, OCaml, Bash, functional programming, type-level programming, advanced abstraction. Proofs: Liquid Haskell, Z3, Hoare logic, theorem proving, verified algorithms, formal logic. Systems: GHC, GHC Core, Cabal, Hspec, CUDA, custom GPU kernels, concurrency, performance, compiler engineering, metaprogramming, Linux. Quant: AI/ML, stochastic processes, time-series analysis, financial systems, accounting and audit." src="assets/stack-light.svg" width="100%">
</picture>

What pulls me in most: formal proofs and theorem proving, verified algorithms, type-level programming, and the compiler itself. I like reading GHC Core to see what my code really became, and I like going all the way down to custom GPU kernels when performance is the point.

## Open source

I learned most of what I know from code other people chose to share, so contributing back feels like the natural thing to do. Reading a real compiler's source teaches you more than any textbook. Getting a review from the people who wrote it teaches you even more. Most of my work goes into the Haskell tools I use every day.

<details>
<summary><b>Merged</b>: Liquid Haskell and Cabal</summary>
<br>

| Project | Change |
| --- | --- |
| [Liquid Haskell #2824](https://github.com/ucsd-progsys/liquidhaskell/pull/2824) | Use let-bound functions as local rewrites in PLE |
| [Liquid Haskell #2823](https://github.com/ucsd-progsys/liquidhaskell/pull/2823) | Check pattern bindings that bind no variables |
| [Liquid Haskell #2820](https://github.com/ucsd-progsys/liquidhaskell/pull/2820) | Handle nested newtypes like single-level ones |
| [Liquid Haskell #2817](https://github.com/ucsd-progsys/liquidhaskell/pull/2817) | Check newtype specs when constructing newtypes with type parameters |
| [Liquid Haskell #2812](https://github.com/ucsd-progsys/liquidhaskell/pull/2812) | Keep refinements on newtype type arguments when unwrapping |
| [Cabal #12656](https://github.com/haskell/cabal/pull/12656) | Document that `Setup.hs` is optional for `build-type: Simple` |

</details>

<details>
<summary><b>In review</b>: Liquid Haskell and Cabal</summary>
<br>

| Project | Change |
| --- | --- |
| [Liquid Haskell #2825](https://github.com/ucsd-progsys/liquidhaskell/pull/2825) | Allow specs to use methods of instances with contexts |
| [Cabal #12756](https://github.com/haskell/cabal/pull/12756) | Don't put a colon in the Hoogle file name of a sublibrary |
| [Cabal #12750](https://github.com/haskell/cabal/pull/12750) | Ignore `--ignore-project` with `--project-dir` or `--project-file` in any order |
| [Cabal #12732](https://github.com/haskell/cabal/pull/12732) | Make `assertOutputDoesNotMatch` actually match the regex |
| [Cabal #12731](https://github.com/haskell/cabal/pull/12731) | Skip the foreign deps check in configure when there is nothing to check |
| [Cabal #12727](https://github.com/haskell/cabal/pull/12727) | Fix a `componentAvailableTargetStatus` crash with duplicate package sources |
| [Cabal #12639](https://github.com/haskell/cabal/pull/12639) | Warn when conflicting `index-state` values resolve to different entries |

</details>

## Teaching

I run the **Shodhsrija Foundation** in India. Through it I teach mathematics and computing, for free, to students in my area who can't afford coaching. So far that's around 50 students, and I'm still teaching today. Explaining a proof to a fifteen-year-old is the best test I know of whether I actually understand it.

## Where I'm heading

Over the next few years I want to help programming become more mathematical. I want to see software whose correctness is proven, not hoped for. In particular, I want to bring Haskell and formal verification into **AI governance**. If we're going to rely on AI systems for decisions that matter, the rules that constrain them should be precise, checkable and verified. I think typed functional programming is one of the best tools we have for that, and I'd like to help prove it.

<details>
<summary><b>Ask me about</b></summary>
<br>

- Liquid Haskell, refinement types, and getting Z3 to agree with you
- Type-level programming and why GHC Core is worth reading
- Building safe financial systems with types
- Hoare logic, verified algorithms, and theorem proving
- Stochastic processes and time-series analysis
- Teaching maths to students who were told it isn't for them

</details>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/quotes-dark.svg">
  <img alt="“Simplicity is prerequisite for reliability.” Edsger W. Dijkstra. “The purpose of computing is insight, not numbers.” Richard Hamming." src="assets/quotes-light.svg" width="100%">
</picture>
