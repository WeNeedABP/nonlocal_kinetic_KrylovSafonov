# Independent audit of PFD30 and its narrow source interface

**18 November 2026.** Source audited:
32acf001124ce16897726bf68e078c30625ee41a,
notes/communication_periodic_invariant_fourier_damping_test.md.

**Verdict: NO_GAP_FOUND in the independent countertest and the stated
version-specific source check.** This excludes the proposed uniform
characteristic-function shortcut, not the repository target or every
other conclusion in the cited paper.

## 1. Actual process and invariant probability

For \(a_h(v)=(1+\varepsilon\cos(v/h))^{-1}\), the bounded positive
time change of the symmetric stable process has generator \(a_hL_\sigma\).
For each fixed \(h\), its smooth coefficient gives the ordinary rich
Feller realization. Its original mark kernel is even and has fixed
upper and lower ellipticity constants independent of \(h\).

On the velocity circle of period \(2\pi h\), the proposed probability
is normalized and satisfies \(a_h\pi_h=(2\pi h)^{-1}dv\).
The periodic stable generator is symmetric under ordinary circle
measure, so the time-changed generator is symmetric in \(\pi_h\);
conservativeness gives its invariance.

The first periodic Fourier coefficient of \(\pi_h\) is
\(\varepsilon/2\). Applying invariance to that bounded periodic
character and factoring out the initial phase proves
\[
 \varepsilon/2
 \le\sup_v\left|E_v e^{i(V_t-v)/h}\right|
\]
at every \(t\). This uses neither convergence to equilibrium nor a
transition-density lower estimate. It contradicts a structural bound
\(C e^{-ct|\xi|^\sigma}\) by either of the stated limit choices.

Adding the kinetic position and using the free-coordinate observation
does not repair the assertion: at zero spatial frequency it is exactly
the same velocity character. The reflected coefficient about a fixed
starting point is \(a_h(2x-y)\), not \(a_h(y)\) in general.

## 2. Primary source checked directly

I independently opened the primary arXiv v1 HTML on 18 November 2026:
https://arxiv.org/html/1108.3246v1
and its abstract/version record:
https://arxiv.org/abs/1108.3246 .

The displayed Theorem 1.2 states the characteristic-function upper
bound for all nonnegative times, under the rich-Feller and symbol
conditions listed in (1.3). Those conditions are the bounded quadratic
symbol growth and conservativeness conditions described in PFD.
The displayed statement does not add a restriction to small times or
spatial reflection invariance. I also read Theorem 2.1(iii) and the
beginning of its reflected-process argument; PFD's distinction between
mark evenness and reflection of the state coefficient is accurate.

This verifies only what that specific arXiv version displays and the
independent test above. No assertion about other versions, corrections,
all applications, or every conclusion of the publication is needed.

## 3. Exact implication

The smooth periodic scalar family already prevents importing the
suggested uniform symbol-to-characteristic-function estimate into the
general kinetic problem. The result does not rule out ordinary density
estimates, single-law continuation minorants, weaker Fourier statements,
or the exact classical Hölder estimate under investigation.
