# Actual ranks have almost bounded variation, and their weighted current is pressure

Date: 2026-11-02. Author: `/root/carrier_packing`.
Status: complete candidate consequence of AAP; independent audit
requested. The Borel trace/renormalization gate remains explicit.

## RLV1. Finite-moment actual-law scope

Use an actual scalar kinetic law X'=V with bounded initial phase,
bounded velocity jumps, zero symmetric drift, and a retained small-mark
row in AAP's fixed near-constant class. The bounded-jump version is
legitimate because AAP allows arbitrary large-mark changes with a
constant error. Then V is a square-integrable martingale with bounded
predictable bracket density, and X has finite second moments.

Work on a buffered strip [s,T]. PTC supplies non-atomic spatial laws
mu_t and a uniform spatial Frostman bound

    sup_x mu_t([x-delta,x+delta])<=C delta^beta.

Let F_t be the continuous cumulative distribution and define the
ACTUAL rank

    R_t=F_t(X_t).

Every R_t is uniform on (0,1), and R is continuous, by uniform
convergence of continuous cumulative distributions under weak
convergence and continuity of X. These are actual adapted ranks,
not an externally chosen rearrangement coupling.

For EVERY p>1,

    E V_p(R;[s,T])<infinity,                           (RLV1)

where V_p is the supremum over finite partitions of the sum of p-th
powers of increments. Thus R has zero quadratic variation along
vanishing-mesh partitions. The finite-moment scope is retained below;
no first moment of an unmodified sigma<=1 stable tail is assumed.

## RLV2. Logarithmic variation of smooth ranks

Let eta_delta be a smooth one-sided probability density supported in
(0,delta), with height at most C/delta, and H_delta its cumulative
primitive. On an independent copy of the actual law put

    R_delta(t)=E'[H_delta(X_t-X'_t)].

Finite first velocity moments and Fubini show pathwise absolute
continuity, with

    d/dt R_delta(t)=E'[eta_delta(X_t-X'_t)(V_t-V'_t)]

at almost every time. In particular

    E TV(R_delta)<=E integral_s^T eta_delta(D_t)|Y_t|dt,
    D=X-X', Y=V-V'.

The AAP potential estimate, BEFORE any bounded-velocity restriction,
has cost C/q for the weight |Y|^(1+q), uniformly for 0<q<=q_0.
Endpoint moments on this strip are uniformly bounded by one fixed
q'<sigma moment plus one; this remains true for the random phase at
the buffered initial time. For 0<r<1,

    E TV(R_delta)<=C r^(-q)/q+C r/delta.

For sufficiently small delta choose r=delta and
q=1/log(1/delta)<=q_0. Then r^(-q)=e and

    E TV(R_delta)<=C[1+log(1/delta)].                  (RLV2)

The approximation error is deterministic and uniform along every
sample path:

    sup_(t in[s,T]) |R_delta(t)-R_t|<=C delta^beta.     (RLV3)

Indeed the two cumulative functions differ only on a spatial interval
of length at most delta, and PTC bounds its mass uniformly in t,x.

## RLV3. Finite p-variation and convergence in variation norm

Choose delta_j=c 2^(-j/beta) so that the RLV3 error is at most
2^(-j-3). For any partition, group its rank increments into sizes
(2^(-j-1),2^(-j)]. Every such increment forces an R_delta_j increment
of at least 2^(-j-2). Therefore the number N_j of increments in that
group is bounded by 2^(j+2) TV(R_delta_j). It follows pathwise that

    V_p(R)<=4 sum_(j>=0) 2^(-j(p-1)) TV(R_delta_j).

Taking expectation and using RLV2 proves RLV1, with cost at most
C sum_(j>=0)(j+1)2^(-j(p-1)). In particular its order as p decreases
to 1 is at most C/(p-1)^2. Countably many rational p and monotonicity
give the pathwise assertion simultaneously for every p>1.

For any fixed 1<p_1<p, boundedness of the ranks and RLV3 also give

    V_p(R_delta-R)
      <=C delta^(beta(p-p_1))
                         [TV(R_delta)+V_(p_1)(R)].     (RLV4)

Thus the smooth ranks converge to R in every p-variation seminorm
with p>1, in probability (indeed the displayed expectation tends to
zero). This is stronger than merely uniform convergence. For a
vanishing-mesh partition and p<2,
sum |Delta R|^2<=max|Delta R|^(2-p)V_p(R)->0, proving the quadratic
variation assertion.

## RLV4. Exact unweighted and velocity-weighted rank currents

For a smooth test psi(t,m), the Young integral

    J_R(psi)=E integral_s^T psi(t,R_t)dR_t

exists and equals ZERO after including the usual endpoint/time terms
for a primitive. Explicitly let Phi(t,m)=integral_0^m psi(t,r)dr.
The chain rule is justified directly by Taylor expansion and zero
quadratic variation:

    integral psi(t,R_t)dR_t
       =Phi(T,R_T)-Phi(s,R_s)-integral Phi_t(t,R_t)dt.

Uniform rank marginals make the expectation of the right side zero.
Thus the unweighted rank current vanishes as a distribution on
time and mass space.

The velocity-weighted Young current is well-defined as well. A
square-integrable martingale has finite q-variation locally for every
q>2: one elementary proof bounds the expected number of greedy
oscillations of size a by C/a^2 using stopped martingale isometry,
then sums over dyadic a; localization bounds large amplitudes.
Choose p>1 close enough to 1 that 1/p+1/q>1. RLV1 and the usual Young
sum estimate then define integration of the cadlag V against the
continuous R, with no common jump issue. RLV4 identifies this integral
as the limit of the smooth-rank integrals. Equivalently, for smooth
phi, integration by parts and the Ito integral give

    E integral V_t phi_m(t,R_t)dR_t
      =E[V_T phi(T,R_T)-V_s phi(s,R_s)]
                            -integral E[V_t phi_t(t,R_t)]dt. (RLV5)

One can verify the identification without a hidden stochastic limit:
phi(t,R_delta) converges uniformly to phi(t,R); its stochastic
integral against V converges in L2 by the bounded bracket density.
The endpoint products converge in L2. Ordinary integration by parts
for the absolutely continuous ranks therefore converges to RLV5,
while RLV4 and Young's estimate identify the pathwise integral.

Now use the finite-moment MAP variables

    u(t,m)=E[V_t | R_t=m],
    A(t,m)=integral_0^m u(t,r)dr,
    Pi=-partial_t A>=0.

The mean of V is constant. Integration by parts in m and then in t
in RLV5 therefore yields the exact POSITIVE current identity

    E integral_s^T V_t psi(t,R_t)dR_t
                            =integral psi(t,m)Pi(dt,dm). (RLV6)

This holds for all smooth tests, with the standard endpoint convention
or compact time support. It does not require whole monokineticity.
It identifies the MAP pressure with an actual Young rank current.

## RLV5. A paid quantile commutator under a whole graph

Suppose additionally that V_t=u(t,R_t) for dt dP-almost every point.
QHI gives partial_t Q=u in H1_t L2_m. For any sequence of deterministic
partitions with mesh tending to zero, the following L1 statement holds:

    E sum_i |Q(t_i,R_(t_(i+1)))-Q(t_i,R_(t_i))|->0.   (RLV7)

Indeed the H1 identity at the uniformly distributed mass label
R_(t_(i+1)) gives

    Q(t_(i+1),R_(t_(i+1)))-Q(t_i,R_(t_(i+1)))
                      =integral_(t_i)^(t_(i+1)) u(a,R_(t_(i+1)))da.

Subtract X_(t_(i+1))-X_(t_i)=integral V_a da, and use
X_t=Q(t,R_t). The total error is bounded by

    integral_s^T E|u(a,R_(right endpoint))-u(a,R_a)|da.

Both rank marginals are uniform for every a, and the ranks become
diagonal in probability by continuity. Approximate u in L1(dt dm)
by a bounded continuous function; each marginal pays its ordinary
approximation error, and the continuous function pays the diagonal
limit. This proves RLV7 without a quantitative modulus for u.

## RLV6. The exact remaining renormalization and trace obligation

RLV6 is not forced to vanish by the unweighted current. Under a whole
graph, the identity V=u(t,R) is known only for ORDINARY dt dP
occupation. Replacing V inside the Young integral by a Borel
representative of u requires a separate trace statement. Moreover a
zero distribution cannot automatically be multiplied by that Borel u.
RLV2 grows logarithmically and does not give uniform total variation
of the rank-current approximations.

This representative issue is not hypothetical. MAP's free
smooth/Cantor mixture has bounded martingale velocities, a whole
ordinary occupation graph, and positive pressure. Its rank-motion
times can be exceptional for ordinary occupation. Thus even finite
variation ranks would not by themselves permit the graph identity
to be substituted into the current without controlling those times.

Likewise RLV7 is zero variation in a TIME-DEPENDENT quantile metric.
Strict monotonicity of each Q_t does not supply one common lower
measure for all its spatial Stieltjes derivatives. No deduction that
R is constant has been made. The new positive results are the actual
low variation, the legitimate product identity, and the paid diagonal
commutator; the passage from ordinary graph occupation to the
velocity-weighted rank trace remains the exact unresolved step.
