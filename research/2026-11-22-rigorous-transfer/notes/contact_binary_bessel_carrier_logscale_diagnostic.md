# Binary observation risk pays the harmonic carrier, but not the full Bessel carrier

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **BCL35-contact**.
Status: exact static identities and countertest; independent audit requested.

The new all-operational classifier budget OLC35 suggests charging the
mass/potential posterior mismatch to a logarithmic binary observation
budget. This note identifies a valid ratio-weighted payment and a precise
limit to that proposal. Even EXACT pure spatial labels, compact original
velocities, positive masses of both labels, and a finite logarithmic spatial
Bayes budget do not control the unweighted Bessel-carrier mismatch at the
natural kinetic Gaussian scales. One fixed lacunary prior suffices.

There is no actual kinetic-law or original global-PDE assertion in the
countertest. In particular it does not refute an estimate using PRR35's
actual evolution or full native material action.

## 1. Exact antecedents and the changed question

The complete sources read for this test were:

* TCM34, `../../2026-11-20-duality-regularisation/notes/
  mollification_two_carrier_colour_entropy_and_zero_defect_test.md`,
  **307fc8cd6a3eb7f8a852e707097c9946581b17b1**. Its exact colour balance
  contains the potential-carrier term `(theta-pi) B:D_v^2 pi`, even for
  a constant original row. Its zero-velocity-source example excludes
  deleting that term by a source-only identity.
* The relative-Fisher carrier obstruction,
  `../../2026-11-19-duality-regularisation/notes/
  duality_relative_fisher_carrier_obstruction.md`,
  **669138f08cfec423d9d9f3421389d2abe2863165**, and its pair estimate
  **3a2f9c2341e592457f00e3a39e6ae46c079be981**. They already show that
  changing the original carrier into the Bessel carrier is not harmless,
  including at the natural stable kinetic covariance.
* OLC35, `communication_operational_logscale_classifier_budget.md`,
  **a09cff9284b5d4f404f2c8ed5c49ae3aba165d1c**, now supplies a finite
  integrated logarithmic base-observation error for the actual pooled
  operational occupation.

The additional question tested here is whether exact spatial purity plus
this finite logarithmic observation budget repairs the binary version of
the carrier replacement. The answer for the full potential-carrier L2
norm is negative. The harmonic ratio weight below is valid.

## 2. An exact positive payment with the harmonic ratio weight

Let mu_0,mu_1 be finite nonnegative measures on a base z and velocity v.
Let J be any probability convolution in v. Let S be a common nondegenerate
Gaussian convolution on the entire phase, with arbitrary fixed cross
covariance. It need not factor into base and velocity kernels. Write

    u_i=S mu_i,       m_i=S J mu_i,
    u=u_0+u_1,        m=m_0+m_1,
    pi=u_1/u,        theta=m_1/m.                         (B1)

The base marginal of S J mu_i equals that of S mu_i: J changes only
velocity, and the base marginal of the additive Gaussian is independent
of the incoming velocity. Denote by Risk_base(S) the optimal error for
the two original base measures observed through that Gaussian marginal.

For a nonnegative two-vector a=(a_0,a_1), set

    B(a)=a_0 a_1/(a_0+a_1),

with value zero at total mass zero. The weighted variance identity gives
pointwise

    B(u_vec+m_vec)-B(u_vec)-B(m_vec)
          = [u m/(u+m)] (pi-theta)^2.                    (B2)

For any binary decision rule phi depending only on the observed base,
B of a labeled density is at most its classification error under phi.
The same rule has identical errors for u_vec and m_vec. Hence

    int [u m/(u+m)] (pi-theta)^2
                         <=2 Risk_base(S).               (B3)

One may take an optimizing rule or an approximating sequence; no density
on the original base is required. B3 is valid for arbitrary finite priors
and for any velocity probability convolution J. Positive probability
mixtures of such convolutions have the same conclusion.

Consequently an OLC logarithmic budget pays the left side of B3 integrated
over the corresponding Gaussian scales. The retained weight is essential:
it is at most both u and m, and can be much smaller than m where the
original observed density is thin.

## 3. One fixed compact, exactly spatially pure prior

Work in one spatial and one velocity dimension. Fix any `0<sigma<2` and
put `p=2/sigma`. Take the actual covariance

    Q_p(h) = [[2 h^(p+2), -h^(p+1)],
              [-h^(p+1), h^p]],       h>0.                (B4)

This is positive definite; S_h denotes its Gaussian probability
convolution. It is the natural stable kinetic covariance used in the
antecedent pair and carrier notes, including its negative cross block.

Fix a velocity probability Bessel kernel J with multiplier
`(1+xi^2/(2m0))^(-b)`, where `m0>0` and `0<b<1` are fixed. The stable
choice `b=1-sigma/2` is allowed. The Gaussian-mixture definition proves
that J is strictly positive and continuous away from zero. Its Gaussian
convolutions converge uniformly to J on compact sets away from zero.
Also, for any probability kernel J,

    ||J*gamma_s||_infinity <= (2 pi s)^(-1/2),             (B5)

where gamma_s is the one-dimensional Gaussian density of variance s.

For n>=1 set

    h_n=4^(-n),
    delta_n=h_n^(1+p/2),
    a=2^(-p)/10,
    w_n=exp[-a h_n^(-p)].                               (B6)

Define the ONE fixed pair

    mu_0=delta_((0,0)),
    mu_1=delta_((1,1))
                  +sum_(n>=1) w_n delta_((delta_n,1)).    (B7)

These are finite measures supported in `[0,1] x {0,1}`. Each label has
positive mass, bounded above and below by fixed constants. The label is
an EXACT Borel function of x: mu_0 is on x=0, and mu_1 is on positive x.
Although the latter support accumulates at zero, mu_1 gives zero mass
to x=0. No spatially ambiguous atom or vanishing total colour is used.

## 4. The logarithmic spatial observation budget is finite

Let R(epsilon) be the Bayes error of the spatial projections of B7 after
adding a Gaussian of standard deviation epsilon. For one atom of weight
w at distance delta>0 from zero, the overlap of its density with the
unit zero atom is at most

    min(w, sqrt(w) exp[-delta^2/(8 epsilon^2)]).            (B8)

The second bound is their Hellinger overlap, obtained by integrating the
geometric mean of the two Gaussian densities. Since
`min(f,sum g_n)<=sum min(f,g_n)`, B8 can be summed over all atoms,
including the atom at delta=1,w=1.

For 0<delta<=1, splitting the epsilon integral at delta gives

    int_0^1 min(w,sqrt(w)exp[-delta^2/(8epsilon^2)])
                                                   d epsilon/epsilon
       <= w log(1/delta)+C sqrt(w).                     (B9)

For the lower interval use s=delta/epsilon and
`int_1^infinity exp(-s^2/8) ds/s<infinity`. The weights B6 decay faster
than geometrically, whereas `log(1/delta_n)` is linear in n. Therefore

    int_0^1 R(epsilon) d epsilon/epsilon < infinity.     (B10)

This implies the same finite bound for the base marginal of B4 after
the change `epsilon=sqrt(2) h^(1+p/2)`. A time coordinate supported
at one common time can be added without changing the Bayes error: its
independent Gaussian observation is label-independent.

The stronger all-subcoupling logarithmic distance condition also holds
for these spatial priors. Every subcoupling out of mu_0 has its first
point equal to zero, so its cost `log^+(1/|x-y|)` is bounded by
`sum_n w_n log(1/delta_n)<infinity`. Thus this example respects that
static consequence of TAR as well as B10.

## 5. The full potential-carrier mismatch stays positive on infinitely many bands

For B7 use the densities and posteriors B1 with S=S_h. There exist
constants c>0 and h_*>0 such that, for every sufficiently large n and
EVERY h in the disjoint band `[h_n,2h_n]`,

    int m_h |pi_h-theta_h|^2 dx dv >= c.                (B11)

Here is a complete density check. Put

    s_x^2=2h^(p+2),       s_v^2=h^p/2,
    A_h={|x|<=h^(1+p/2)/10,  2<=v<=3}.                 (B12)

Conditional Gaussian factorization of B4 gives the zero-atom density

    u_0(x,v)=gamma_(2h^(p+2))(x)
                         gamma_(h^p/2)(v+x/(2h)),      (B13)

while the n-th color-one atom contributes

    w_n gamma_(2h^(p+2))(x-delta_n)
          gamma_(h^p/2)(v-1+(x-delta_n)/(2h)).          (B14)

Write `A=v+x/(2h)` and `D=1+delta_n/(2h)`. The logarithm of B14/B13 is

    log w_n +(2x delta_n-delta_n^2)/(4h^(p+2))
                                      +(2AD-D^2)/h^p. (B15)

On the band in B11, `delta_n<=h^(1+p/2)` and
`log w_n>=-h^(-p)/10`. On A_h, the middle term in B15 is bounded below
by a constant. Uniformly there, A lies in `[2-o(1),3+o(1)]` and
D=1+o(1), so `2AD-D^2>=2` for all sufficiently small h. Thus B15
tends to positive infinity uniformly. Since all other color-one atoms
only increase u_1, this proves

    inf_(A_h) pi_h ->1

along every such band.

On the other hand convolution of B13--14 in v gives

    m_0(x,v)=gamma_(2h^(p+2))(x)
                    (J*gamma_(h^p/2))(v+x/(2h)).       (B16)

Its last factor is uniformly bounded below by a positive constant on
A_h. The analogous factor for a color-one atom at delta is
`(J*gamma_(h^p/2))(v-1+(x-delta)/(2h))`.

Split these atoms into delta<=h/4 and delta>h/4. For the first group,
that last argument stays in a fixed compact interval away from zero,
so its factor is uniformly bounded above. The ratio of its spatial
Gaussian to the zero-atom spatial Gaussian is bounded above by
`exp[x^2/(4h^(p+2))]`, a uniform constant on A_h. The total weight of
atoms with delta<=h/4 tends to zero as h tends to zero.

For the second group, for small h the same spatial Gaussian ratio is
at most `exp[-delta^2/(8h^(p+2))]<=exp[-c h^(-p)]`.
The velocity factor is at most `C h^(-p/2)` by B5. The total mass of
this group is uniformly finite, including the macroscopic atom at 1.
Its contribution therefore also tends uniformly to zero. We have proved

    sup_(A_h) m_1/m_0 ->0,       hence sup_(A_h) theta_h ->0.  (B17)

Finally the m_0 mass of A_h is bounded below: the x interval in B12
has a fixed positive fraction of its Gaussian mass, and the integral
of the last factor in B16 over v in [2,3] has a fixed positive lower
bound. Combining this with B15 and B17 proves B11.

Each disjoint band has logarithmic width log 2. Consequently

    int_0^(h_*) int m_h |pi_h-theta_h|^2 dx dv dh/h
                                                       =infinity. (B18)

The same pair has the finite base budget B10 and hence, by B3, a finite
harmonic-carrier mismatch budget. The failure is exactly the change
from `u m/(u+m)` to m.

## 6. What is excluded, and what remains available

B18 excludes an all-prior implication from finite logarithmic spatial
Bayes error, even with exact pure spatial labels and compact velocities,
to a finite logarithmic L2 mismatch under the entire Bessel carrier.
Adding a finite all-subcoupling logarithmic spatial-distance bound does
not repair it. The rare nearby opposite atoms can dominate the original
very thin Gaussian velocity likelihood in a region carrying a fixed
amount of the broadened Bessel population.

This does NOT show that TCM34's full signed Hessian pairing is adverse or
divergent. Even a constant-row physical evolution may have cancellations
or data processing that are absent from this static norm. The example is
not an actual PRR law, does not satisfy a native global PDE, and does not
retain the all-operational material-action hypothesis as an evolution
statement. Those remain genuine possible additional payments.

The exact positive statement B3 can still be used whenever a proposed
binary entropy calculation retains its harmonic ratio weight. A proposed
replacement by m must instead use a further actual-time identity, a
native-field comparison stronger than static spatial purity, or a
different signed combination. OLC alone does not license that step.
