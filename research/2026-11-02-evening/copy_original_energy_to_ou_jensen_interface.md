# What original martingale energy would have to pay in the OU averaging route

Date: 3 November 2026. Author: `/root/copy_current`.
Status: proved conditional estimates and scope tests; audit requested.
Inputs: LOA, blob `4ebff8be2e946322c5cb44e5eeaeb0e617a14907`, ERF,
and the original full-row sharp martingale energy. No target closure.

## OEJ1. The exact large-mark estimate under a common occupation law

Let G_s(xi) be the logarithmic profile family in LOA, with its actual
even multiplier k_s between lambda and Lambda. Define

    Gamma_s(G_s)(xi)=integral
          |G_s(xi+(0,w))-G_s(xi)|^2 k_s(xi,w)nu(dw).

Let J_L be LOA's positive common-time Jensen defect and split it into
marks |w|<=r and |w|>r. For the large-mark part, Cauchy--Schwarz on
the product of normalized logarithmic time and the finite mark measure
gives the pointwise bound

    J_L^(>r)(xi)
       <=C r^(-sigma/2)
                     [avg_s Gamma_s(G_s)(xi)]^(1/2). (OEJ1)

Indeed `|delta_w^2G_s|` is at most the sum of its two first-increment
absolute values, `nu{|w|>r}=C r^(-sigma)`, and the lower row pays
their squares. Constants depend on d,sigma,lambda,Lambda.

For ANY common positive occupation measure mu on comparison time
times phase, of total mass at most T, this implies

    integral J_L^(>r) dmu
       <=C r^(-sigma/2)
            [T integral avg_s Gamma_s(G_s) dmu]^(1/2). (OEJ2)

The word COMMON is mathematical: the same mu is used for every s.
An integral of Gamma_s against a different mu_s for each s is not
the right side of OEJ2.

If, in addition, every G_s has a uniform upper velocity Hessian K on
all the relevant small receiving segments, the exact positive Jensen
defect gives

    integral J_L^(<=r) dmu<=C T K r^(2-sigma).      (OEJ3)

Only an upper second-difference bound is needed. Thus a paid common
energy tending to zero AND a paid uniform semiconcavity bound would
control the full integrated Jensen defect. For fixed K,T the optimized
bound has order
`K^(sigma/(4-sigma)) T^(2/(4-sigma)) E^((2-sigma)/(4-sigma))`,
where `E=integral avg Gamma_s dmu`, when the optimizing r lies in the
allowed small-mark range. Neither uniform assumption is presently
supplied for the original sharp profile on the OU hitting law.

## OEJ2. Quadratic energy alone cannot pay the linear defect

There is a simple auxiliary calibration even with a common, fixed,
smooth positive base density. Work in scalar velocity and strict
contrast. Put

    a_n=n^(-sigma),      b_n=sqrt(a_n),
    G_+=b_n+a_n sin(nv),       G_-=b_n-a_n sin(nv),

with equal logarithmic weights. For large n both profiles lie in
[0,1], converge uniformly to the binary value zero, and have stable
quadratic energies bounded by

    Gamma(G_+)+Gamma(G_-)<=C a_n^2 n^sigma
                                      =C n^(-sigma)->0. (OEJ4)

But their average is the constant b_n. Their opposite second
differences give exactly

    J_n(v)=c_sigma (Lambda-lambda)a_n n^sigma |sin(nv)|. (OEJ5)

For any fixed smooth probability density positive on an interval,
its integral tends to a strictly positive constant, by elementary
periodic averaging. Thus even common-law energy, near-binary values,
and nonnegativity do not alone bound J by a quantity tending to zero.
The uniform upper Hessian in OEJ3 fails here at the rate
`a_n n^2=n^(2-sigma)`.

These two profiles are NOT asserted to be consecutive states of an
actual admissible kinetic solution or a sharp failure family. The
calibration only rules out an inference from the listed energy/value
budgets alone. A proof could still use the original equation and
chronology to obtain a stronger estimate; that additional step is
precisely what cannot be replaced by quadratic Cauchy--Schwarz.

## OEJ3. A finite-rate row change can legally transfer capped energy

There is a limited law comparison that IS available. Start with one
actual original logtime law P, with predictable multiplier k. Change
only |w|>r to another predictable even multiplier k' in the same
range, keeping the original small row and the same deterministic OU
drift. The likelihood is the finite-intensity stochastic exponential

    Z_T=exp{integral_(|w|>r) log(k'/k)dN
                    -integral_0^T integral_(|w|>r)(k'-k)nu(dw)dt}.

For every p>1 it is a true mean-one likelihood and

    E_P Z_T^p<=exp(C_p T r^(-sigma)).              (OEJ6)

One verifies this by extracting the exponential martingale with
multiplier `(k'/k)^p`; the remaining predictable exponent is
`integral[(k'/k)^p-1-p(k'/k-1)]k nu dt`, bounded by the displayed
constant. Evenness preserves every finite-annulus drift cancellation.
No first absolute large-jump moment is used, including at sigma<=1.

For a nonnegative continuous accumulated energy A with E_P A<=C alpha,
stop its clock at a fixed level N. Then `0<=A^N<=N`, and Holder gives

    E_Q A^N
       <=exp(C_p T r^(-sigma))
                       N^(1/p)(C alpha)^(1-1/p),
    Q(A reaches N by T)
       <=exp(C_p T r^(-sigma))
                       (C alpha/N)^(1-1/p).       (OEJ7)

These are genuine predictable clock stops. If they are used in a
Dynkin argument, their actual terminal faces must be retained; the
probability bound does not turn a stopped law into an un-killed one.
For fixed r,N the transferred error vanishes as alpha decreases.

This finite-rate mechanism is inherited in spirit and scope from
the already read FDG/FGR/PRE path-likelihood arguments, rather than
being a new unrestricted equivalence theorem. The exact bound shows
what it can pay in this proposed interface.

## OEJ4. Why it does not yet produce the required common law

The OU hitting row in ERF is selected from ONE fixed averaged test.
To make its phase occupation independent of logarithmic time s,
one would need a common full row, or a proved common dominating
occupation law. OEJ6 changes only large marks. If the original
small row depends on s, that dependence remains in the changed law.
It therefore does not turn

    avg_s integral Gamma_s(G_s) dmu_s

into `integral avg_s Gamma_s(G_s) dmu` for a common mu.

Changing every small mark is not justified by the uniform row ratio.
Already two constant stable intensities a!=b have mutually singular
path laws on a nonzero time interval. To see this, count velocity
jumps in dyadic annuli `r<|w|<=2r`. Their means are
`c_(d,sigma) a T r^(-sigma)` and their variances equal their means.
Along dyadic r, Chebyshev probabilities for a fixed relative error
are summable. Hence the normalized counts converge almost surely
to the intensity constant and distinguish a from b. Adding the
common continuous OU drift changes none of these jump counts.
This is an actual stable-row calibration, not a nonadmissible control.

At a finite cutoff OEJ6's exponent also diverges as r decreases.
If the selected smooth test had a UNIFORM upper velocity Hessian,
keeping the original small row would cost only `C K r^(2-sigma)`
in its generator. The two-stage limit could then be legal for that
ONE time-indexed original law. It still does not supply the common
s-independent phase law required by OEJ2, and the original sharp
profiles do not have the uniform K needed for the full small-mark
Jensen estimate.

## OEJ5. The precise occupation comparison that would suffice

In the backward logarithmic chronology, an original profile is
evaluated as `G(S-a,Z_a)` along a law with row indexed by S-a, where
S is the initial logarithmic time and a is comparison time. To pay
LOA's uniform logarithmic average on a common hitting population,
one needs a quantitative comparison between the joint measure

    da mu_a(dxi) ds/L

and the ACTUAL marked occupation with current index s=S-a. A bounded
Radon--Nikodym density, an appropriate uniformly integrable density
with a capped energy clock, or another explicitly proved common-law
source estimate would suffice for the large-mark bound. The original
O(alpha) martingale energy supplies only its own actual occupation.

Replacing uniform logarithmic time by the posterior law of s given
the observed phase changes the averaging operation. Its evolving
posterior then contributes an observation-refitting current; it is
not LOA's original fixed average. The earlier full-copy and source-age
calculations retain exactly this sort of current, so it cannot be
dropped here by a relabeling of the prior.

The remaining executable route is consequently concrete: prove the
common marked-occupation comparison and a small-mark Jensen payment
using MORE of the original equation than its quadratic energy, or
work with the actual posterior average and pay its complete refitting
current. OEJ1--7 establish the available conditional estimates and
show which proposed shortcuts do not establish those missing steps.
No claim is made that the unrestricted target has been resolved.

## OEJ6. Logarithmic rescaling does not erase its energy weight

The normalization itself has an exact cost that should be kept even
before addressing the common-law issue. At logarithmic index s,

    Gamma_(k_s)(G_s)(xi)
       =exp((2gamma-sigma)s)
                     Gamma_K(U)(-exp(-sigma s),scaled xi). (OEJ8)

Along backward logarithmic comparison time a, with current index
s=S-a, the corresponding original time has
`|dt|=sigma exp(-sigma s)da`. Hence

    sigma Gamma_(k_s)(G_s)da
                         =exp(2gamma s)Gamma_K(U)|dt|.    (OEJ9)

Thus an ORIGINAL energy estimate along that exact chronology transfers
with a factor at most exp(2gamma L) on 0<=s<=L. Existence of such an
original estimate for every required starting law is an additional
premise; OEJ9 does not manufacture it from the two anchored laws.

For ERF's compact-oscillation reduction, one could choose a growing
logarithmic window with `L->infinity` and `gamma L->0`. Its endpoint
term N/L vanishes while this normalization factor stays bounded.
Therefore the length of the averaging window alone is not an
obstruction in that regime. It still leaves BOTH the common-law
comparison and the small-mark linear Jensen defect identified above.

### Exact inherited likelihood sources

* `../2026-10-28-window/reset_trace_path_entropy.md`, blob
  `7afa85b361c9c2758a9e533e3df66b01736ec6cd`.
* `../2026-10-28-window/reset_trace_finite_difference_girsanov_overlap.md`,
  blob `58483b2c8a38aed7e6c931d1e51c304f8ab0a0f3` (FDG).
* `../../finite_gaussian_reset_equivalence_20261027a.md`,
  blob `a06c35eb2fc4d22e87eb10c4b2af38bfc30a3733` (FGR).

Those notes already distinguish finite-channel changes from general
infinite-activity kernel changes and retain the actual likelihood cost.
