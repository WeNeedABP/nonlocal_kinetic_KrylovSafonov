# Conditional information can have an arbitrarily narrow Gaussian-amplitude spike

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.

Status: complete auxiliary counterexamples to three proposed universal
amplitude comparisons. Independent audit requested. These are observation
examples, not counterexamples to the kinetic target.

`/root/adjoint_duality` asked whether a TWO-SIDED fixed heat band could
control pointwise conditional Brier Fisher after the known one-sided
comparisons failed. The rare-prior two-atom example below answers no.
The auditor independently suggested the balanced-colour duplication
also developed below. `/root` then proposed the especially simple
common-background Hellinger example in Section 5; its exact computation
is included with that attribution. All underlying coloured measures are
FIXED while the heat amplitude varies.

Write G_t for the one-dimensional heat kernel with variance 2t. For
finite nonnegative measures 0<=n<=p, of p-mass one, put

    p_t=G_t*p, n_t=G_t*n, beta_t=n_t/p_t,
    V(t)=int p_t beta_t^2,
    F(t)=int p_t |partial_x beta_t|^2.              (S1)

At positive t, Gaussian integration by parts gives

    V'(t)=-2F(t).                                  (S2)

The identity is exact for the finite Gaussian mixtures used below.
It does not say that F is monotone.

## 1. Two unequal atoms: a complete explicit calculation

Fix a>0, L>1, and set

    epsilon=1/(1+exp L),
    p=(1-epsilon)delta_0+epsilon delta_a,
    n=epsilon delta_a,
    t_L=a^2/(4L).                                  (S3)

Let ell(s)=1/(1+exp(-s)). Under the rare component
`Y=a+sqrt(2t) Z`, Z standard normal, the log posterior odds are

    log(beta_t(Y)/(1-beta_t(Y)))
       =-L+k+sqrt(2k)Z,     k=a^2/(4t).             (S4)

Also `partial_x beta_t=(a/(2t))beta_t(1-beta_t)` and
`p_t beta_t=epsilon G_t(.-a)`. Consequently

    t F(t)=k epsilon E[ell(S)(1-ell(S))^2],
    S=-L+k+sqrt(2k)Z.                              (S5)

At t=t_L this is the exact scalar integral

    t_L F(t_L)/epsilon
       =sqrt(L)/(2sqrt(pi))
          int_R ell(s)(1-ell(s))^2 exp(-s^2/(4L))ds. (S6)

The integrand without its last Gaussian factor is integrable, and

    int_R ell(s)(1-ell(s))^2 ds
       =int_0^1 (1-u)du=1/2.

Thus dominated convergence proves

    t_L F(t_L) ~ epsilon sqrt(L)/(4sqrt(pi)).        (S7)

For an elementary lower bound with no asymptotic notation, restrict
S6 to -1<=s<=1. The logistic factor is bounded below there, and
the last Gaussian factor is at least exp(-1/4) for L>=1. Hence
`t_L F(t_L)>=c epsilon sqrt(L)` with an absolute c>0.

In contrast, `0<=V(t)<=epsilon` at EVERY amplitude. Therefore

    V(t_L/2)-V(2t_L)<=epsilon.                      (S8)

In fact the ratio of the left side to epsilon tends to one: at t_L/2
the random log odds in S4 are `L+2sqrt(L)Z`, while at 2t_L they are
`-L/2+sqrt(L)Z`. Use `V(t)/epsilon=E ell(S)` and bounded convergence.
Combining S7--S8 proves

    t F(t) <= C [V(t/2)-V(2t)]                      (S9)

is FALSE for every universal finite C. The same proof defeats any
fixed band [a_0 t,b_0 t] with 0<a_0<1<b_0: its total potential
drop is at most epsilon, while S7 is unchanged. Indeed even the
whole amplitude drop is insufficient for S9 with a universal C.

The peak reflects a rare component becoming detectable over a narrow
log-amplitude window. It is not a change of the source weights as t
varies.

## 2. Globally balanced colours and uniformly bounded support

Set a=1 and duplicate the block at positions 4 and 5, with the colours
swapped. Explicitly,

    p^bal=(1/2)[(1-epsilon)delta_0+epsilon delta_1
                    +(1-epsilon)delta_4+epsilon delta_5],
    n^bal=(1/2)[epsilon delta_1+(1-epsilon)delta_4].  (S10)

The p-mass is one and each colour has mass exactly 1/2. Every prior
is supported in [0,5], so there is no unbounded-support or total-moment
loophole. The critical amplitude is t_L=1/(4L).

Here is a quantitative check that the duplication does not create a
large band debit. If the block index were revealed, its conditional
potential would be

    V_revealed(s)=1/2-epsilon+V_two_atom(s).         (S11)

The true V^bal(s) is no larger, and its deficit from S11 is the
conditional variance caused by hiding the block. It is bounded by
the probability of misclassifying the block using the threshold 5/2.
For every s<=2t_L, each atom is at least 3/2 from that threshold, so
the Gaussian tail gives

    0<=V_revealed(s)-V^bal(s)<=C exp(-9L/8)=o(epsilon). (S12)

It follows that

    V^bal(t_L/2)-V^bal(2t_L)<=epsilon+o(epsilon).    (S13)

For the pointwise Fisher lower bound, restrict x to
`|x-1|<=1/(4L)`. The first block's log posterior odds lie in [-1/2,1/2],
its derivative is bounded below by cL, and its density is bounded
below by `c epsilon sqrt(L)`. The other block's density divided by
the first is at most C exp(-8L), and its derivative ratio is at most
`C L exp(-8L)`, by the explicit Gaussian formula. Hence the full
posterior derivative on this interval is still at least cL for
sufficiently large L. Integration over its length 1/(2L) proves

    t_L F^bal(t_L)>=c epsilon sqrt(L).              (S14)

Thus S9 remains false with balanced colour masses and compact support.

## 3. Even a fixed posterior floor does not repair a band comparison

Fix 0<delta<1/2, for example delta=1/4, and replace the balanced colour
measure by

    n^delta=delta p^bal+(1-2delta)n^bal.             (S15)

It still has mass 1/2 and satisfies `delta p^bal<=n^delta<=(1-delta)p^bal`.
At EVERY amplitude and output,

    beta^delta=delta+(1-2delta)beta^bal.

Therefore both its Fisher and every drop of V are multiplied exactly
by (1-2delta)^2. The counterexample persists even with a uniform
posterior bound away from zero and one.

More generally let eta be twice continuously differentiable and
strictly concave on [delta,1-delta], with

    0<c_eta<=-eta''<=C_eta<infinity.

For the homogeneous entropy `E_eta(t)=int p_t eta(beta_t^delta)`,
the same heat calculation gives

    E_eta'(t)=int p_t[-eta''(beta_t^delta)]
                                      |partial_x beta_t^delta|^2. (S16)

Thus its instantaneous dissipation is comparable to F^delta, while
its increase across the band is at most C_eta times the Brier drop.
Equations S13--S14 consequently refute a universal fixed-band control
by ANY such functional.

For binary Shannon entropy, `-eta''=1/[beta(1-beta)]`; for Hellinger
affinity, `eta(beta)=sqrt(beta(1-beta))` and

    -eta''(beta)=1/[4(beta(1-beta))^(3/2)].           (S17)

Both satisfy these bounds on [delta,1-delta]. In particular BOTH

    t F(t)<=C[H_Shannon(2t)-H_Shannon(t/2)]

and

    t A'(t)<=C[A(2t)-A(t/2)]                        (S18)

fail in the stated class of fixed coloured measures. The second A
is the actual affinity `int sqrt(n_t(p_t-n_t))`.

If pure, disjoint initial colour supports are desired, split each
mixed atom in S15 into two distinct atoms at distance eta_L, carrying
its two colours. For each fixed L, as eta_L tends to zero the Gaussian
densities and their derivatives converge at all three positive
amplitudes in the band. The bounded homogeneous entropies converge
by L1 contraction and their continuity on finite measures; the local
Fisher lower bound S14 persists on its compact interval. Choose eta_L
small enough after L. This gives the same failure with disjoint pure
labels. The small-scale colour mixing occurs below the tested band
and cannot be charged to that band's entropy increase.

## 4. Smooth priors and higher dimensions

Convolving the fixed initial coloured measures by a Gaussian of
variance 2zeta replaces every positive amplitude t by t+zeta.
For example take zeta=t_L/100 and recenter the critical test amplitude
so its effective amplitude is t_L. The local Fisher lower bound loses
only the fixed factor t/(t+zeta), while the two-atom band drop remains
bounded by epsilon and the separated-block error remains o(epsilon).
Thus smooth positive initial densities also give counterexamples.
The uniform posterior floor from S15 is preserved by convolution.

Embedding the construction in the first coordinate and using the same
independent Gaussian in the remaining coordinates gives the identical
ratio in every dimension. No singular observation or vanishing output
density is used at the tested positive amplitudes.

## 5. A second, especially simple Hellinger counterexample

The following construction was proposed by `/root`. It needs no balanced
duplication or posterior-floor transformation. Let epsilon=exp(-L),
and take two fixed feature measures of equal mass one,

    mu0=(1-epsilon)delta_0+epsilon delta_a,
    mu1=delta_0.

Let f_i(t)=G_t*mu_i and

    A(t)=int sqrt(f_0(t) f_1(t)).

Its exact heat derivative is

    A'(t)=(1/4)int sqrt(f_0 f_1)
                             |partial_x log(f_0/f_1)|^2.     (S19)

Writing `R=G_t(.-a)/G_t`, one has
`f_0=G_t[(1-epsilon)+epsilon R]` and f_1=G_t. At
`t_L=a^2/(4L)`, under the rare Gaussian component,
`S=log(epsilon R)=sqrt(2L) Z`. Direct substitution into S19 gives

    t_L A'(t_L)
       =(L epsilon/4) E[exp(S)/(1-epsilon+exp(S))^(3/2)]. (S20)

The relevant scalar integral is exact:

    int_R exp(s)/(1-epsilon+exp(s))^(3/2) ds
                         =2/sqrt(1-epsilon).        (S21)

Its integrand is dominated uniformly for epsilon<=1/2 by an integrable
multiple of exp(s)/(1+exp(s))^(3/2). Applying dominated convergence
to the Gaussian density of S in S20 proves

    t_L A'(t_L) ~ epsilon sqrt(L)/(4sqrt(pi)).        (S22)

On the other hand A(t)>=sqrt(1-epsilon) at all t, because f0>=
(1-epsilon)f1, while Cauchy-Schwarz gives A(t)<=1. The ENTIRE
available affinity increase therefore satisfies

    0<=A(b)-A(a)<=1-sqrt(1-epsilon)<=epsilon,
                                  0<a<b<infinity.  (S23)

Thus even the whole Hellinger increase cannot dominate tA'(t) by a
universal constant. This establishes the proposed Hellinger failure
directly, independently of the bounded-curvature reduction in Section 3.

## 6. Numerical reconstruction and exact scope

The companion script in `../computations/amplitude_spike_check.py`
evaluates the exact scalar integrals S6 and the S8 band drop. It gives:

| L | tF/epsilon | band drop/epsilon | ratio/sqrt(L) |
|---:|---:|---:|---:|
| 4 | 0.24001213 | 0.59467614 | 0.20180070 |
| 16 | 0.53789819 | 0.94013265 | 0.14303784 |
| 64 | 1.11425460 | 0.99991557 | 0.13929358 |
| 256 | 2.24955630 | 1.00000000 | 0.14059727 |

The proved limit is `1/(4sqrt(pi))=0.1410473959`; the computation is
only a reconstruction check and is not needed for the proof.

The exact amplitude-average identities such as S2 remain valid. One
may average the actual Fisher over a band or select an amplitude
after a legitimate fixed-family integral. What fails is the proposed
UNIFORM transfer from that integrated information to the Fisher at a
prescribed amplitude. None of these examples is an actual kinetic
counterexample, and they do not refute a source-correlated estimate
with additional hypotheses on the same actual history.
