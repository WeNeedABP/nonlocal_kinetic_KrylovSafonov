# A preselected uniform observation clock pays both terminal velocity samples

Date: 2026-10-26. Author: `/root/crossing_geometry`.
Status: written auxiliary proof; author checked; independent review pending.
The exact unrestricted Holder target remains unresolved.

This uses OCG's supergeometric steering, but samples its observation age
uniformly on a fixed interval BEFORE running either path. A terminal
likelihood restriction then pays the unbounded Gamma energy at that clock.
There is no final reset and no singular crossing-time trace. The fresh
terminal velocity U is an independent sample, not an incoming physical
jump. Both changes from the actual velocities to U are explicitly paid.

## RCS1. Inputs, independent clock, and actual reference law

Use the independently reviewed sources:

- OCG: `one_coordinate_geometric_steering_20261026.md`, frozen
  `0d7cdbfeb77664d6d9e3ed111b870007e93ef84b`;
- RLM: `sharp_single_reset_likelihood_20261026.md`, frozen
  `b43f2fa25dced7ab73272ad5b1c5f6265a262265`;
- SCI: `steering_classical_interface_20261026.md`, frozen
  `764547c3adad09528467d3acd4cd30ac93844a29`.

Their actual-law, compact stopping, essential source, exterior receiving,
and original-generator consistency conventions remain in force. In
particular one can use SCI's full additive lambda-stable baseline plus
finite residual proposals, with the exact original ellipticity constants.

Let P be the independent pair of these original approximating paths,
with backward transport X_i'=-V_i and common physical start time t_star.
The initial state assumptions are those of OCG, including
|x_0-x_1|<=r_0/2. Let G and T_star=65r_0 be OCG's fixed structural times.
Set H_*=r_0/16 and, independently of the entire original pair, choose

    Theta uniform on [0,H_*],    A=G+Theta.

Reveal A at time zero. It is an independent initial random variable, so
conditioning on A does not reveal any future driving noise. Physical
observation time will be S=t_star-A.

Let tau_i be the original path's first exit from the comparison region
|X_i|<3/4, |V_i|<3/4, with any exit jump retained. For controlled paths
use the same canonical exit rule. The comparison stop is

    tau=min(A,tau_0,tau_1).

The paths can be globally continued after this stop for marginal-law
statements, but all controls and PDE comparisons stop there.

## RCS2. Shift the OCG stages to end exactly at A

For 0<l<=r_0/256, use OCG's scales r_k and the least n with r_n<=l/4.
Conditional on Theta, shift every OCG preliminary-stage time by Theta.
The initial waiting time is now

    Theta+32 sum_{k=n}^infinity r_k
       <=r_0/16+r_0/24=5r_0/48.

On OCG's global noise event |W|<2, so the relative position at the first
stage is bounded by

    r_0/2+2(5r_0/48)=17r_0/24<r_0.

This is the only changed initialization check. The local stage noise
bounds, clock probabilities, clipped receiving centers, and contraction
proof are identical, conditional on the preselected Theta. Their constants
do not depend on Theta. All stages end exactly at A, and A<T_star.

Only coordinate 0 is reset. Do NOT add OCG's final observation reset.
Call the resulting actual controlled law Q_l. Its success event is

    E_l={A<tau_0, A<tau_1, |X_0(A)-X_1(A)|<=l}.

The retained strict-exit convention can be changed on equality events
without consequence by the corresponding stopping convention. OCG's
good event implies E_l, conditional on every Theta, so

    Q_l(E_l)>=3/4.                                    (RCS2.1)

This asserts proximity only at A. It does NOT give maintained proximity
over the whole interval [G,G+H_*], and cannot replace FWP in an identity
that requires a whole path segment inside a tube.

## RCS3. A polynomial second moment and a terminal likelihood restriction

Let R be the compatible marked likelihood of the preliminary stages,
stopped at tau. Their deterministic ratio bounds are exactly OCG6's
preliminary bounds, uniformly in Theta. Put

    A_l=product_{k=0}^{n-1}(1+M_k).

OCG6's sum of deterministic logarithms and RLM4 give structural C,p>0
such that

    E_P R^2=E_Q R<=A_l<=C l^(-p).                    (RCS3.1)

For a fixed epsilon_cap=1/4, define

    B_l={R<=A_l/epsilon_cap},    C_l=E_l intersect B_l.

Markov's inequality under Q gives Q(B_l^c)<=epsilon_cap. Hence

    Q_l(C_l)>=1/2.                                   (RCS3.2)

For every nonnegative path quantity F, bounded or unbounded,

    E_Q[1_{C_l}F]
       <=E_Q[1_{B_l}F]
       =E_P[R1_{B_l}F]
       <=(A_l/epsilon_cap)E_P F.                    (RCS3.3)

This is a restriction of the actual law, not a new martingale dynamics.
No optional-stopping identity is asserted under the restricted measure.

## RCS4. The untouched path and observation clock have their original joint law

Coordinate 1 is never reset. More precisely, under Q_l the pair
(A, the entire coordinate-1 path) has exactly its P law. One way to see
this without a martingale-problem uniqueness assertion is to condition
P on A and on the complete second path. The first original path remains
independent of these variables. Its added densities are predictable in
its own filtration with the conditioned second path treated as a fixed
external trajectory; their bounds remain deterministic. RLM's bounded-rate
likelihood construction therefore gives

    E_P[R | A, entire second path]=1.                (RCS4.1)

The comparison stop includes the second path's now-fixed exit time, which
is a permissible bounded external stopping horizon for this conditional
first-path construction. Integrating RCS4.1 proves the asserted marginal
identity. Equivalently, in the explicit original-plus-added construction
the second driving noises are not altered by the first-coordinate resets.

In particular A stays uniform on [G,G+H_*] under Q_l, independently of
the second original path. Dependence of the first path on A is allowed.

## RCS5. Uniform-clock sampling of actual original energy

Let 0<=f<=1 be the normalized classical solution. Its original backward
drift has absolute value at most eta, and the first/second initial gaps
f and 1-f are at most epsilon. Let

    0<delta=epsilon+eta T_star<1.

For either original path, its own-exit square identity gives

    E_P integral_0^{T_star wedge tau_i}
                    Gamma_i(f)(r,X_i(r),V_i(r))dr<=3delta.

The clock A is independent of the physical original paths under P.
Consequently Tonelli gives the exact sampling bound

    E_P[1_{A<tau_i}Gamma_i(f)(A,X_i(A),V_i(A))]
                                                <=3delta/H_*. (RCS5.1)

This is a deterministic-time average, not an energy estimate at an
arbitrary hitting or crossing time. Applying RCS3.3 to this nonnegative
quantity yields

    E_Q[1_{C_l}Gamma_0(f)(A,X_0(A),V_0(A))]
                           <=3A_l delta/(epsilon_cap H_*).    (RCS5.2)

By RCS4.1 the second coordinate needs no likelihood loss:

    E_Q[1_{C_l}Gamma_1(f)(A,X_1(A),V_1(A))]
                                                <=3delta/H_*. (RCS5.3)

The original first-coordinate stopped low gap has P expectation <=delta;
its terminal likelihood restriction gives

    E_Q[1_{C_l}f(S,X_0(A),V_0(A))]
                                         <=A_l delta/epsilon_cap. (RCS5.4)

For the second high gap, either its actual unchanged-generator stopping
identity or RCS4.1 and positivity gives

    E_Q[1_{C_l}(1-f(S,X_1(A),V_1(A)))]<=delta.        (RCS5.5)

On C_l, tau=A, so all these terminal variables refer to the same clock.
Exit values on the complementary paths are not discarded in deriving
the optional and square identities.

## RCS6. A fresh terminal velocity sample paid at both actual positions

After the paths and C_l have been determined, sample U independently
with a fixed bounded probability density H_U supported in B_{1/2}.
No physical reset is asserted at A. On the admitted source range,

    H_U(u)<=C K_i(S,X_i(A),V_i(A),u),    i=0,1.

Therefore, conditionally on the recorded paths,

    E_U |f(S,X_i(A),U)-f(S,X_i(A),V_i(A))|^2
                   <=C Gamma_i(f)(A,X_i(A),V_i(A)).

Equations RCS5.2--3 and Cauchy--Schwarz show that the SAME retained record
obeys

    E_Q[1_{C_l}{f(S,X_1(A),U)-f(S,X_0(A),U)}]
       >=1/2-C A_l delta-C sqrt(A_l delta)-delta-C sqrt(delta). (RCS6.1)

Here epsilon_cap and H_* are fixed structural constants absorbed into C.
With A_l<=C l^(-p), choose

    l=delta^a,    0<a<1/p.

Then all errors vanish. Unlike the shrinking-window OCG final-tag formula,
there is no additional delta/l cost or restriction a<1. The terminal
sampling proof pays both velocity changes explicitly, so it does not
assign an unproved low/high label to a fresh unobserved velocity.

## RCS7. Exact domination by original occupation records

Define the original normalized observation measure for coordinate i by

    nu_i^P(phi)=(1/H_*) integral_G^{G+H_*}
       E_P[1_{r<tau_i} integral H_U(u)
                 phi(t_star-r,X_i(r),u)du]dr,

for nonnegative Borel phi. Let mu_i,l be the actual retained marginal
of (S,X_i(A),U) under 1_{C_l}Q_l. Then RCS3.3, the independent reference
clock, and RCS4.1 give, as positive measures,

    mu_0,l <=(A_l/epsilon_cap) nu_0^P,
    mu_1,l <=nu_1^P.                                  (RCS7.1)

The first density bound is polynomial in 1/l and is not asserted to be
structurally uniform. The second has constant one. Both measures have
mass at least one half and are coupled by the SAME record with
|X_0-X_1|<=l. Their common (S,U) marginal additionally satisfies the
uniform structural bound

    common marginal <= H_*^(-1)
      1_{[t_star-G-H_*,t_star-G]}(S)dS H_U(u)du.       (RCS7.2)

Indeed U is independent of C_l and A is uniform under Q_l; restricting
the paths can only decrease that marginal. SCI supplies qualitative
spacetime absolute continuity of each nu_i^P for every fixed microscopic
parameter, hence also of these retained records. No uniform spatial
density or spatial translation modulus follows from these dominations.

## RCS8. Exact remaining obligation and parameter order

The construction supplies full-position proximity, a fixed absolutely
continuous observation clock, explicit original-occupation domination,
and paid fresh terminal velocities at polynomial widths. It bypasses
the particular singular crossing-time and intense-tag-trace issues.

The unresolved requirement is an upper bound tending to zero for the
SAME signed spatial action in RCS6.1. One cannot discard its cap and
success restriction when applying a prospective measure estimate, nor
infer individual spatial translation compactness from RCS7.1--2.
The construction also does not supply maintained proximity required by
whole-interval tube-current identities; use FWP for those instead.

For an original target solution, prescribe a positive delta upper bound
with a consistency allowance, choose l from it, and only then choose
SCI's microscopic parameter so the generator residual fits that allowance.
All ratio, probability, clock and domination constants above are uniform
in that parameter. No raw rough-process limit is needed.
