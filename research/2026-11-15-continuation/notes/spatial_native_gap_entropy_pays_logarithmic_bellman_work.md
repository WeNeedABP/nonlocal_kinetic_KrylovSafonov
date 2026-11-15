# The native control gap pays logarithmically weighted full Bellman work

Date: 2026-11-15 UTC. Authors of the derivation: /root/spatial_trace
and /root, with the precise division recorded below.
Abbreviation: **NGE**, version 1.
Status: new native measure domination and entropy estimates;
independent audit requested. No receiving normal trace is inferred.

The continuous Doob--Meyer losses of the two Bellman envelopes dominate
their actual full ground-state curvature as random measures. Applying
a decreasing convex entropy to their common control gap consequently
pays a logarithmic weight on BOTH full curvature terms. A related
two-coordinate entropy gives an unregularized jump entropy budget for
the normalized pair of Bellman costs.

All estimates are on the SAME original NLA natural law. They involve
its full physical marks, the exact NGB centered increment D_g, and the
possibly singular continuous loss measures. No density of those losses
is assumed.

## 1. Exact fields, loss measures and native source error

Work on a prereward strip, so A(t)=1 in NGB/NCG. Define

    P_0=F,          P_1=1-F^-,
    S=P_0+P_1=1+G,
    G=F-F^-,        0<=G<=1,          1<=S<=2.        (NGE1)

Both P_i are nonnegative bounded supermartingale fields under the
original natural q^g law. On the same Poisson filtration as QSD,

    P_i(t,Z_t)=P_i(s,z)+M_i(t)-M_i(s)-(K_i(t)-K_i(s)),

where each K_i is continuous, predictable and increasing. The first
is QSD's K; the second comes from the complementary upper Bellman
construction. Thus

    dG=dM_0+dM_1-dK_sum,          K_sum=K_0+K_1.      (NGE2)

From any original starting state,

    E(K_sum(T)-K_sum(s))=G(s,z)-E G(T,Z_T)<=G(s,z).   (NGE3)

For the immutable source bit I, the usual H_I is P_I. Since
G<=P_0 and G<=P_1, the original source measures satisfy

    int G dB <= int H_I dB = d_src,

where B denotes the summed tagged literal source and M_src its mass.
Every assertion below also holds conditionally from a deterministic
state; the source average is performed only afterward.

Write

    A_g P_i =int |D_g P_i(w)|nu(dw),

with exactly NGB5's two receiving ground ratios. This is not the
ordinary unweighted centered curvature.

## 2. The actual loss dominates curvature as a random measure

Let kappa be NGB's original Hamiltonian margin, lambda/8.
For each i and on every actual baseline continuation,

    dK_i(r) >= (kappa/2) A_g P_i(r,Z_r)dr.            (NGE4)

Here is a conditional proof which does not assume a classical equation
for the limiting field. Let P_(i,n) be its smooth NGB approximants,
with the expanding control annuli E_n and decreasing penalty epsilon_n.
Before reward their exact equation has drift -J_(i,n), and NGB7 gives

    J_(i,n)>=(kappa/2)int_(E_n)|D_g P_(i,n)|nu
                                      -C epsilon_n.

Fix deterministic a<b in the prereward strip and any event A in F_a.
The bounded classical Dynkin identity implies

    E[1_A int_a^b J_(i,n)dr]
                       =E[1_A(P_(i,n)(a)-P_(i,n)(b))].

Local uniform convergence gives convergence of the two bounded endpoint
values. Conditional Fatou in time, paths and full physical marks gives

    (kappa/2)E[1_A int_a^b A_gP_i dr]
                           <=E[1_A(K_i(b)-K_i(a))].              (NGE5)

Every fixed nonzero mark eventually belongs to E_n. The omitted
penalty is bounded by C epsilon_n(b-a) and vanishes. No full curvature
of an approximant outside its control annulus has been used.

The full curvature integral is integrable by the same bound with A=1.
Thus P_i+(kappa/2)int A_gP_i is a class-D supermartingale: it is bounded
in absolute value by 1 plus the integrable terminal curvature integral.
It has the decomposition

    initial +M_i-[K_i-(kappa/2)int A_gP_i].

The bracketed process is continuous and predictable. Uniqueness of
the Doob--Meyer decomposition, or equivalently uniqueness of the
predictable finite-variation part of a special semimartingale, makes
it increasing. This proves the random-measure inequality NGE4.

The deterministic-interval identities extend to the actual source
times by the already constructed strong Markov family, or by the
same conditional argument from every deterministic (s,z). No new
martingale-problem choice or control-radius renewal is involved.

## 3. Entropy of the nonnegative control gap

For 0<eta<=1 define the convex decreasing regularization

    phi_eta(g)=(g+eta)log((g+eta)/(1+eta))-(g+eta),
    phi_eta'(g)=log((g+eta)/(1+eta))<=0,      0<=g<=1.

Its full jump Bregman remainder is

    d(g'+eta | g+eta),
    d(a|b)=a log(a/b)-a+b.

Apply the complete jump chain rule to G in NGE2. Both finite-variation
terms have favorable signs:

    E int_s^T int Q d(G_++eta | G+eta)nu(dw)dr
     +E int_s^T log((1+eta)/(G+eta))dK_sum

       =E phi_eta(G_T)-phi_eta(G_s)
       <=phi_eta(0)-phi_eta(G_s).                   (NGE6)

There is no estimate of K_sum by a physical-time density. The last
inequality uses the maximum of the decreasing phi_eta on [0,1].
At a fixed positive eta the second derivatives are bounded, so the
already established full native brackets justify the jump chain rule;
localization is removed by the displayed nonnegative terms.

Let eta decrease to zero and use Fatou on both nonnegative measures.
With the usual extended relative entropy at zero, the result is

    E int_s^T int Q d(G_+|G)nu(dw)dr
        +E int_s^T (-log G)dK_sum
              <=G_s(1-log G_s).                    (NGE7)

At G_s=0 the right side is defined as zero. Values such as
0 times infinity are interpreted by the nonnegative regularized
limit, not by deleting a set where the loss could be concentrated.

Combining NGE4 with NGE7 and NGE3 gives the actual full work estimate

    E int_s^T (1-log G)
                    [A_gF+A_gF^-](r,Z_r)dr
         <=C_kappa G_s(1-log G_s).                 (NGE8)

Every mark remains inside A_g, including its natural receiving ratios.
The logarithmic weight is evaluated at the ACTUAL sender and actual
control gap. This is stronger than merely knowing a future unweighted
potential. It is not an estimate at arbitrary received spatial points.

The function g(1-log g) is increasing and concave on [0,1]. Source
integration, G_s<=H_I(s), and Jensen therefore yield

    E_B int Q d(G_+|G)
       +E_B int (-log G)dK_sum
       +E_B int (1-log G)[A_gF+A_gF^-]dr

          <=C_kappa d_src log(e M_src/d_src).        (NGE9)

Each integral is over its complete source continuation to the chosen
prereward terminal time; fixed anchor averages or restrictions only
decrease the nonnegative terms. At d_src=0 the right side is zero.

## 4. Entropy of the normalized common Bellman pair

Put pi_i=P_i/S. These are common tag-independent fields,
pi_0+pi_1=1, and S is bounded below by one.

The convex homogeneous negative entropy

    Phi(P)=sum_i P_i log(P_i/S)

has derivatives log pi_i<=0. To justify its boundary behavior, replace
P_i by P_i+eta, apply the finite smooth chain rule, and then use Fatou.
Both K_i terms are again favorable. Its exact jump Bregman remainder is

    B_Phi(P_+|P)=S_+ D_Bern(pi_+||pi).              (NGE10)

Indeed homogeneity cancels the sender linear term, leaving
sum_i P_(i,+)log(pi_(i,+)/pi_i). Consequently

    E int_s^T int Q S_+ D_Bern(pi_+||pi)nu(dw)dr
        +E sum_i int_s^T (-log pi_i)dK_i
                         <=-Phi(P_s).              (NGE11)

This proof does not presume that pi_i is a martingale, that S is
constant, or that pi satisfies a closed projected equation.

If the source's own-bit error is e_I=P_I(s), then
min(P_0,P_1)<=e_I and S<=2. For a=min(P_0,P_1) and b the other
coordinate,

    -Phi(P)=a log((a+b)/a)+b log(1+a/b)
            <=a log(2/a)+a
            <=e_I log(2e/e_I).

The convention at a=0 is by continuity. The scalar upper bound is
increasing and concave on [0,1], so integration yields

    E_B int Q S_+ D_Bern(pi_+||pi)
       +E_B sum_i int (-log pi_i)dK_i
                <=d_src log(2e M_src/d_src).        (NGE12)

In particular the normalized common pair has an UNREGULARIZED full
jump entropy budget of order d_src log(1/d_src). NRE's simpler
single-F vector needed a positive color floor because 1-F is a
submartingale; the two complementary UPPER costs make both loss
signs favorable here.

Since G<=P_i and S<=2, pi_i>=G/2. This relates the two logarithmic
weights, but does not identify a logarithm of the shifted harmonic
H_e with either one. Such a new comparison would still need proof.

## 5. Exact scope for the live posterior problem

NGE4--12 give paid logarithmic native work and normalized-pair entropy.
They remain valid under a bounded auxiliary ground-law comparison
of the type used in NRE for nonnegative integrands, with its explicit
structural constants. They do not extend to an arbitrary changed
spatial occupation, a Palm trace, or a conditional receiver refit.

In particular NPP's posterior average of H_e uses a different incoming
conditional prior after a mark. Neither -log H_e nor that output score
is bounded by -log G just because the original sender is near its own
bit. A proposed use must retain this distinction and the source
chronology.

The next concrete action is to use the normalized pair pi, whose
native entropy is finite without a color floor, in the signed
relative-entropy/refit ledger. Any new quotient drift, receiving
S_+/S factor, and actual loss term must remain explicit.

## Exact sources and provenance

- NGB v2, ../../2026-11-13-continuation/notes/natural_bellman_envelope_and_linear_recent_fidelity.md,
  2c07b3240b5265ba83bfe59e03f373e114d57ef8, especially NGB7,
  NGB9, NGB14 and the local uniform full-law limit in Section 5.
- NCG v1, ../../2026-11-14-continuation/notes/conditional_two_sided_gap_pays_normalized_final_counts.md,
  6ab5fe9211e61239379e37d3895fc1ce0b2e60d1:
  the exact complementary upper field and common gap.
- QSD v1, b2a3a73f191efa766fc21411a36ad74e2e478f8c;
  root audit 0b62b8ea3c2f2ae01c5835f5b5494e276e2f3976:
  the complete continuous Doob--Meyer loss convention.
- NHC v2, spatial_native_entropy_coercivity_for_relative_harmonic_jump_ratios.md,
  4f7a5da76af683eb3959ffb61adc3c0e83a65302:
  the preceding relative jump-cost estimate with a positive floor.

The normalized-pair entropy and the proposed measure domination were
identified by /root/spatial_trace. Parent /root independently reopened
the complete NGB proof, verified the conditional domination mechanism,
and proposed the sharper common GAP entropy in Section 3. The detailed
regularization, source aggregation and full receiving coefficients
above were checked here before freezing this version.

The unrestricted target and NPP19 remain unresolved. Fixed window:
2026-11-15 14:37:22 UTC through 2026-11-16 00:37:22 UTC.
