# The positive-weight obstruction has an explicit Lr threshold

Date: 2026-10-29. Author: `/root/coupling`; exponent observation by
`/root`. Status: elementary corollary, author checked.

Use NPW, `coupling_no_positive_weight_l2_origin_countertest.md`,
Git blob `059d21f924eb6f69f33bb2f227b85ab58be1cc36`, with a fixed
superharmonic degree eta in (0,kappa), kappa=3/4, and its fixed
admissible sigma sufficiently close to two. Put p=1+sigma.

Whenever an actual origin hit has positive probability strictly
inside a spacetime patch D=J times (-delta,delta), no strictly
positive bounded terminal weight gives an Lr(D) spatial occupation
density for ANY

    r>p/(1+eta).                                     (LPT1)

For finite r, let r'=r/(r-1). The inequality in (LPT1) is exactly

    (sigma-eta)/p < 1/r'=1-1/r.

Choose b between these two numbers. The deterministic test
g(t,x)=1_J(t) zeta_delta(x)|x|^(-b) belongs to L^(r')(D), since
b r'<1. On a sufficiently small phase ball it dominates
R^(-(sigma-eta)), so OCE and NPW3 give its infinite path integral
on the interior-hit event. If the weighted occupation had density
f in Lr, Holder's inequality would bound its pairing with all
bounded truncations of g by ||f||_r ||g||_(r'). Tonelli and monotone
convergence contradict positivity of the weight on that event.
For r=infinity the same proof uses an integrable test with
(sigma-eta)/p<b<1.

In particular NPW's fixed eta=2/3 example excludes every

    r>3(1+sigma)/5,

with the same fixed coefficient and law; choosing a different test
exponent b for each r does not change either. It includes r=2.
The PCK version has the exclusion on every prescribed nonempty
interior J and neighborhood of x=0. NPW's separate smooth-product-
start version has it on at least one such interior time patch.

The general-theta statement allows thresholds approaching
p/(1+kappa)=p/(gamma-1) as eta increases to kappa, but its
sufficient closeness of sigma to two may depend on eta. No common
fixed sigma for all eta tending to kappa is asserted. The endpoint
r=p/(1+eta), and smaller r, are not decided by this power test.
No sharp field, immutable spatial tag, or classical counterexample
is produced by this corollary.
