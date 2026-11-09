# An unchanged common physical law has the source-clock decomposition

Date: 2026-11-09 UTC. Authors: `/root` (unchanged-law observation) and
`/root/cohort_decoder` (inverse phase factors and exact interlacing).
Abbreviation: USC.
Status: **auxiliary actual-clock corollary; independent audit requested.**

Inputs: FPR `7c1ff7b4ed5a69584c75f81e158f04698308def3`; FSA
`673f720a5ed36f6f03816bd46e9f9504ac385afc`; HPI
`4b634b0f797637932076ec6346b7230dd28641f6`. The new physical law in
FSA is not required for this corollary. Its phase-multiplicative
argument and HPI's explicit interlacing proof are used as tools.

## 1. Remove a genuine deterministic subchannel on strict prefixes

Fix the selected FPR common Hunt phase family Q with explicit row
q=q_epsilon, and a finite strip containing a terminal L. Let
h^L(t,w) be a deterministic nonnegative even Lebesgue source density
such that

    0<=h^L(t,w)<=q(t,z,w)nu(w)/2   for EVERY z,
    f^L(t)=int h^L(t,w)dw<infinity,
    int_s^t f^L(r)dr<infinity whenever s<t<L.            (USC1)

A sufficient pointwise condition is h^L<=lambda nu/4. The full
terminal clock may be infinite. The parameter L is fixed in the
following argument; if a diagonal family is used, h is jointly
measurable in (L,t,w) and the SAME old Q family is used on a fixed
larger strip. Suppress L in the formulas.

Put p(t,z,w)=h(t,w)/[q(t,z,w)nu(w)]<=1/2. On each strict prefix
the negative phase likelihood is

    Z^-_(s,t)=exp(int_s^t f(r)dr)
                  product_(s<r<=t)(1-p(r,Z_(r-),Delta V_r)).
                                                               (USC2)

The product includes all actual nonzero physical velocity jumps.
It is well defined and strictly positive: sum p is finite almost
surely on a strict prefix, and -log(1-p)<=2p. Its squared likelihood
clock obeys

    int_s^t int p^2 q nu <=(1/2)int_s^t f<infinity.     (USC3)

The localized square calculation gives a true mean-one prefix
martingale from every birth. Changing Q by USC2 produces a common
prefix family R with complete row

    q(t,z,w)nu(w)-h(t,w).                              (USC4)

The row is even and retains at least half the old lower stable
bound. The phase functional is multiplicative, so the same Bayes/
strong-Markov argument as FSA gives a Borel common R continuation
on strict prefixes. The selected R is this particular perturbation
of the selected Q; no uniqueness of either martingale problem is
invoked. No native small-error assertion under R is needed.

## 2. Add back the channel: the phase law is exactly Q

Relative to R, add the genuine deterministic h source. The positive
prefix phase likelihood is

    Z^+_(s,t)=exp(-int_s^t f(r)dr)
       product_(s<r<=t)
          [1+h(r,Delta V_r)/
                    (q(r,Z_(r-),Delta V_r)nu(Delta V_r)-h(r,Delta V_r))].
                                                               (USC5)

This is again a true prefix martingale; its jump ratio is at most
one and its deterministic squared clock is at most int f. For each
actual phase path the two factors multiply EXACTLY to one:

    Z^-_(s,t) Z^+_(s,t)=1,                            (USC6)

since 1+h/(qnu-h)=1/(1-p), and the exponential factors cancel.
Consequently the positive perturbation of R is the ORIGINAL
selected Q family on that prefix, from every birth. This conclusion
uses actual phase densities, not just equality of generators.

HPI's nonnegative product-subset/iterated-compensator argument now
identifies the positive perturbation of R with interlacing the
selected R kernels and an independent Poisson source clock of rate
f(t). Given a source time t, the true receiving phase is
(x,v+w), with w drawn from h(t,w)/f(t). Subsequent residual segments
use R from that exact phase. This constructs a marked extension of
the UNCHANGED Q path law in which all the source events are genuine
physical jumps. No extra jump or endpoint is inserted into a Q
trajectory after its law has been fixed.

The marked extension has independent exogenous clock initially,
and conditional on that clock the residual and source channels
are common to both initial tags. Its source compensator is h,dw,dt.
It can equivalently be realized by the usual independent marking
of Q jumps with probability p; the phase density calculation above
is sufficient for the asserted interlacing law.

## 3. Native source-clock dissipation belongs to the original law

Apply HPI12--17 to this R/source interlacing. If mu_t^C is the
conditional tagged incoming phase law given the past source times,
and G_t is convolution in velocity by h/f, then

    E_Q int_0^L f(t)[r(mu_t^C G_t)-r(mu_t^C)]dt
       =E_Q sum_(S_j<L) int mu_(S_j-)^C(dz)G_(S_j)(z,dz')
                       [b_(S_j-)^C(z)-beta_(S_j+)^C(z')]^2
       <=E_Q[(I-F(L,Z_L))^2]
       <=C[D_alpha(T_*)+e(T_*)].                       (USC7)

For finite prefixes replace L by T<L. The infinite-clock statement
is obtained from the nonnegative prefix sums and their uniform Q
native bound. For the displayed terminal right side one may instead
telescope any fixed finite prefix through the remaining common
conditional channels and then use the terminal predictor; equivalently
condition on the full countable clock and pass the finite-channel
data-processing inequality. The weaker uniform C[D_alpha+e] bound
already follows directly by monotone convergence of prefix estimates
and is sufficient in applications.

All native expectations here are under Q, whose unmarked path law
has not changed. No near-bit fidelity, raw drift, or curvature bound
under the residual R is used. Each score is defined under its own
conditional incoming/receiving measure. The source clock remains an
observation; hiding it is not free, and no ordinary physical b_t
receiving-null-set identification is supplied by USC.

If the full terminal clock is infinite, the marked extension on
strict prefixes is consistent and its unmarked projection is Q
on every prefix. Q already supplies the actual terminal phase and
common Hunt continuation. Thus there is no terminal likelihood
limit to prove for USC, nor a need to choose an unrelated residual
terminal law. A jointly measurable L schedule is handled with the
same prefix kernels and the same fixed Q family.

The corollary applies to a deterministic subchannel used in an OSW
schedule whenever USC1 is checked. It does not assert the remaining
spatial trace, copied-row covariance, or clock-hiding comparison.
