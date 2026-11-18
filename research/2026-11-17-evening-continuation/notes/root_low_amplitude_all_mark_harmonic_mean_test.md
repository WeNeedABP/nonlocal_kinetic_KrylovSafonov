# An all-mark low-amplitude test for the fractional-score current

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **LHM28**, version 1.
Status: exact one-time source-current construction. It is not a native
future-strip solution, a classical target counterexample, or a refutation
of an integrated argument. It shows why the low-amplitude term in NFS28
cannot be discarded even after every physical mark is retained.

## 1. One actual Gaussian observation and one receiver field

Use the two equal-mass phase sources from FSC28:

    z0=(-eta,-a), z1=(eta,a), d=(eta,a), eta>0, a>0,
    A=|d|/epsilon, b=a/(epsilon |d|), c=Phi(-A).

The Gaussian covariance is epsilon^2 Id. At the lower-color source,
the exact active half-space backprojection for the observed minimum is

    c_plus(h)=Phi(-A+b h),
    c_minus(h)=Phi(-A-b h).

At the reflected upper source the formula is reflected. Choose one
sender amplitude u_s with `0<u_s<=delta/2`. On the ENTIRE lower spatial
slice define the active receiving amplitude by

    u0(-a+h)=2u_s c_minus(h)/(c_plus(h)+c_minus(h)),
    u1=0.                                                    (LHM1)

Define the reflected upper slice analogously. The fields are smooth
and bounded, and

    u0(-a+h)+u0(-a-h)=2u_s,
    0<u0(-a+h)<2u_s<=delta.                                 (LHM2)

Thus the paired second difference of the active coordinate is exactly
zero at each sender for EVERY mark. The other coordinate is identically
zero on that entire spatial slice. These two slice prescriptions can
be joined into one smooth phase field through a region where both
endpoint coordinates vanish. For example use raw W=delta-u0 on the
lower slice and W=1-delta+u1 on the upper slice, with a monotone smooth
spatial interpolation and delta<1/3. All raw values remain in [0,1].

This is one receiver field declared before integrating the Gaussian
output. No receiving value is chosen separately for different outputs.

## 2. The full paired current is strictly negative

Observe the squared coordinates `(u_i/delta)^2` and take their Bayes
minimum. Both sender masses are equal, so the actual active decision
sets are precisely the two complementary Gaussian half-spaces above.
The initial observed minimum is

    E=(u_s/delta)^2 c.                                      (LHM3)

At each source give the field a zero material time jet. By LHM2,
`L_q u_i=0` for EVERY even row q, so the native drift is zero and
the strict SAC inequality `b u_i>=c_SAC int|delta^2 u_i|nu`
is satisfied at that sender with equality. The raw original equation
also has zero right-hand diffusion at these source jets, for every
even comparison row. No positive native drift term has been omitted.

After integrating the actual output first variation, the paired
receiving power average at the lower source is

    [c_plus u_plus^2+c_minus u_minus^2]/2
       =2u_s^2 c_plus c_minus/(c_plus+c_minus).             (LHM4)

Consequently the complete physical-plus-live current is

    J=(u_s/delta)^2 int q(h)
       [2c_plus(h)c_minus(h)/(c_plus(h)+c_minus(h))-c]
                                      |h|^(-1-sigma) dh.    (LHM5)

The same even q may be used at the two reflected sources; a positive
weighted sum gives the same sign if their rows differ. This expression
already includes the entire convex square birth and all tails.

The Gaussian distribution function Phi is strictly log-concave.
Therefore, for every h!=0,

    sqrt(c_plus(h)c_minus(h))<c,
    2c_plus(h)c_minus(h)/(c_plus(h)+c_minus(h))<c.             (LHM6)

For completeness, if m(x)=phi(x)/Phi(x), then
`(log Phi)''=-m(x)[x+m(x)]<0`. For x>=0 the sign is immediate;
for x<0 the identity `phi(x)=int_(-infinity)^x (-t)phi(t)dt`
gives `m(x)>-x`. This proves strict log-concavity directly.

Thus J<0 for every strictly positive elliptic row. Near h=0 the
bracket in LHM5 is O(h^2), and at infinity it is bounded by c, so
the complete stable integral is finite for every 0<sigma<2.

## 3. Large-score size, not merely a sign

There are constants A0,c0,C0 depending only on sigma and the row
bounds such that, when A>=A0,

    c0 [bA]^sigma <= -J/E <= C0 [b(A+1)]^sigma.             (LHM7)

For the upper bound, on `|b h|<=1/(A+1)` the smooth logarithmic
derivatives of Phi and a symmetric Taylor expansion give a loss
bounded by `C c (A+1)^2 b^2 h^2`. Outside this region the harmonic
mean lies between zero and c. Splitting the stable integral gives
the upper estimate, with the actual upper row bound retained.

For the lower bound restrict to `b h in [1/A,2/A]`, together with
the reflected marks. The elementary tail estimate

    Phi(-A+t/A)/Phi(-A) -> exp(t)

holds uniformly for t in the compact interval [-2,2]. One direct
proof writes the ratio as the integral of the logarithmic derivative
m(-A+theta/A)/A, which converges uniformly to 1 by
`A<m(-A)<A+1/A` and its shifted versions. The normalized harmonic
mean in LHM5 therefore converges uniformly to `1/cosh(t)`.
For t in [1,2], this is separated from 1. Integrating those marks
and using the actual lower row bound proves the lower estimate.

This gives a full stable NEGATIVE current of fractional score size
at low-amplitude senders. It cannot be removed by replacing the
quadratic Gaussian score by its sigma power alone.

## 4. Exact remaining scope

The construction is compatible with the instantaneous SAC constraint
because its paired curvature is zero at the two actual source points.
It does not assert SAC on a whole time strip for this fixed profile.
The finite future evolution and the original near-bit initial law
are additional requirements and remain available to an integrated
proof. In particular, the two low-amplitude atoms here are not
silently substituted for BSH's original near-cap initial mixture.

NFS28 correctly isolates these sources in J_low. Any proposed full
fractional-current closure must control their signed contribution
using the actual native evolution, a proved receiving ledger, or a
different observable. An unweighted small mass statement does not
turn LHM5 into a favorable current after a concave outer power.

Sources read: NFS28 v1 `9495f8d5f316ed7a139eb4075090b355b61a8dbe`;
FSC28 v1 `4b8eaa03182ebb940a753563da674428693d82cf`;
SAC28 v1 `0a22dbb8a01d3f61706da22733dc219b4af7ee5f`.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
