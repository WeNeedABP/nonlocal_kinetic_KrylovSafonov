# Source-weighted cone comparison under a log-semiconvex prior

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **UCP32**, version 1.1.
Status: proved bounded-mark energy lemma and exact hard-cap application.
It does not pay the remaining endpoint-cap marks or the native live
power current.

HLC32, blob `1ebd563ca1b228bb7b1c50e4796836dd92aada3a`, proves that an
observed prior formed by convolving its hard-cap density with ANY
finite nonnegative latent measure satisfies a global lower bound on
the Hessian of its logarithm. This additional prior information permits
a source-weighted canonical-path comparison, beyond the endpoint-minimum
comparison in GCE32. Arbitrary positive priors do not satisfy the
hypothesis below. The construction uses full intervals of slopes;
it does not replace a continuous angular measure by atoms.

## 1. Statement with every weight retained

Let z=(x,v) belong to R^(2d), let D_s w=(s w,w), and put
nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. Suppose P>0 is C2 and

                  Hess log P >= -M Id,      M>=0.       (UCP1)

Let u be any measurable function with values in a Hilbert space.
All inequalities below are valid for nonnegative extended integrals.
For R>0 define

    E_0(R)=int_(|w|<=R) int P(z)
                      ||u(z+D_0 w)-u(z)||^2 dz nu(dw).

There are fixed slope intervals J subset (-1,0), bounded away from
both endpoints, and constants C_d,sigma such that

    E_0(R) <= C exp(C M R^2)
       int_J int_(|w|<=8R) int P(z)
                    ||u(z+D_s w)-u(z)||^2 dz nu(dw) ds. (UCP2)

Both sides use the ORIGINAL source density P. No shifted prior,
moderate-density restriction, or point-evaluation bound on u is used.
The constants are independent of u,P,R and M apart from the displayed
exponential. If a cone density is bounded below by omega_*>0 on J,
its weighted energy can replace the right side at cost omega_*^-1.

## 2. A finite family of slope blocks always contains an uphill path

Take two disjoint blocks

    J_1=[-7/8,-5/8],       J_2=[-3/8,-1/8].

Within each take the leftmost and rightmost subintervals of length
1/16, denoted A_j and B_j. For s in A_j and t in B_j, t-s>=1/8.
The exact two-segment decomposition is

    D_0 w = a+b,
    a=[t/(t-s)]D_s w,      b=[-s/(t-s)]D_t w.          (UCP3)

Both coefficient magnitudes are at most eight, and
|a|,|b|<=8 sqrt(2)|w|. At a fixed z,w write

    l(r)=grad log P(z).D_r w.

This is affine in r. At least one of the two disjoint blocks has no
sign change of l in its interior. On that block l(s) and l(t) have
the same weak sign, while t/(t-s)<0 and -s/(t-s)>0. Consequently at
least one of grad log P(z).a and grad log P(z).b is nonnegative.
The identically zero affine function satisfies both alternatives.

Choose the eligible block measurably, and choose the uphill segment
first. For every pair of slopes in that block there is therefore a
path z -> z+a_* -> z+D_0w with

    grad log P(z).a_* >=0,
    P(z+a_*) >= exp(-M|a_*|^2/2)P(z)
                  >=exp(-64 M R^2)P(z).              (UCP4)

The second line is the integrated Hessian lower bound, not a bound
on the possibly unbounded score of P.

## 3. Integrating the paths does not introduce a Jacobian assumption

The Hilbert triangle inequality gives

    P(z)||u(z+D_0w)-u(z)||^2
     <=2P(z)||u(z+a_*)-u(z)||^2
        +2 exp(64 M R^2)P(z+a_*)
                        ||u(z+D_0w)-u(z+a_*)||^2.   (UCP5)

Average over the full product A_j x B_j of the eligible block, whose
measure is the fixed value 1/256. Bound the result by the sum over
BOTH blocks and BOTH segment orders. This removes all z,w-dependent
selection indicators BEFORE making any change of source variable.
Each remaining path has fixed s,t and fixed coefficients in UCP3.
In its second term use the literal translation z'=z+a_*. This is a
Lebesgue-measure-preserving translation for the fixed mark w, not the
potentially nonsmooth map chosen by the uphill selector.

Both terms are now ordinary source-weighted directional energies.
Under w'=c w, the stable measure transforms as
nu(dw)=|c|^sigma nu(dw'), and |w'|<=8R. The coefficient magnitudes
are uniformly bounded and the unused slope variable integrates over
a fixed interval. Summing gives UCP2, with J=J_1 union J_2.
Tonelli and localization of the nonnegative integrals justify the
calculation also when an energy is infinite. No regularity of u is
required.

## 4. Exact scope for the ordinary-scale hard-cap observer

At physical age h use HLC's normalized coordinates

    (x,v)=(c h^(1+1/sigma) X, c h^(1/sigma) V),
    t_eff=a c^(-sigma).

Retain the inherited HLC/WNC amplitude hypothesis
`t_eff>=T_0(d,sigma,m)` for the fixed observer weight m. No half-amplitude
law is used here, so no additional half-amplitude threshold is needed.
For every observed prior P=K_h*mu, its normalized log Hessian is
bounded below by -C_m/t_eff. The constant C_m and the threshold may
depend on the fixed m through the inherited kernel proof. The normalized
WNC cone measure has slope
s in [-1,0], weight (1+s)^m, and mark cap (1+s)^(1/sigma).
On J, the weight is at least 8^(-m) and the mark cap at least
8^(-1/sigma). Thus UCP2 applies to the physical vertical core

    |w|<=R_0 c h^(1/sigma),
                R_0=8^(-1-1/sigma),                 (UCP6)

and its enlarged path marks all remain in the actual observer cone.
If D_M denotes the corresponding source-weighted energy for the
physical Levy measure M_h, the conclusion is

    int_(|w|<=R_0 c h^(1/sigma)) int P(z)
          ||u(z+D_0w)-u(z)||^2 dz nu(dw)
       <= [C 8^m/a] exp(C C_m R_0^2/t_eff) D_M/h.    (UCP7)

All coordinate Jacobians cancel on the two sides. The factor a h
in M_h explains exactly the 1/(a h) conversion. For an endpoint
birth energy with coefficient a, that factor a cancels. The same
argument works for an arbitrary finite-measure Hilbert row if its
energy is the SAME source-weighted square; it creates neither a
bounded mark-diagonal evaluation nor a finite-rank factorization.

## 5. What this does not pay

The physical endpoint birth also contains marks above the core in
UCP6. For marks close to its maximal hard cap, UCP3 requires a larger
mark than the observer permits at a fixed interior slope. The proof
therefore does not extend to those marks by changing constants.
The earlier endpoint support/codimension and live-power calculations
remain relevant.

Nor does UCP2 automatically compare a general power-loss Bayes regret:
the Hilbert square triangle inequality in UCP5 is an explicit premise
of this proof. Any conversion from a growing-power decision regret
must retain its actual power-dependent constants and original live
field variation. Finally, the factor 8^m is retained; increasing the
observer weight exponent does not provide a free absorption claim.

The explicit 8^m is not the only possible m dependence: C_m and T_0
are retained as above. The concrete gain is narrower: HLC's actual
observed prior repairs
the source-weighted two-slope argument on a fixed small physical mark
core without requiring a global bound on its logarithmic score.
