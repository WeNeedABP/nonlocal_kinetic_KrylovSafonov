# Original segments with genuine barycentric contact resets

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **OCR35-contact**.
Status: **written auxiliary law/resource theorem; independent audit requested**.
The finite reset count is arbitrary and every bound below is uniform in it.
The law is explicitly an auxiliary hybrid, with original evolution between
the prescribed resets. No stability theorem for measurable original rows,
or original-law identity for the hybrid, is asserted.

## 1. Exact hypotheses and provenance

The contact geometry is the finite-stage theorem
`contact_global_envelope_regularisation_and_deficit_price.md`, exact
`6f43b8bd441121bb327946470e9a6a07cb2aa831`. The fixed-alpha original
source/true-exit discipline is the same as NMP34/CMF34 and the current
scheduled-reset note
`communication_unscaled_height_moments_through_scheduled_resets.md`.
The present resets differ from its independent absolute-velocity resets:
they use an attained full-phase contact representation and gain the own
exponential in conditional expectation. This favorable gain pays an
arbitrarily large FINITE number of resets without a count factor.

Use elapsed time r in [0,T], drift C z with C constant, and the actual
original increment-even row k(r,z,w) in [lambda,Lambda] against
nu(dw)=|w|^(-d-sigma) dw, 0<sigma<2. Denote the original material generator

    A_k=partial_r+Cz dot grad_z+L_k.

Let the SAME globally defined classical bounded field 0<G<=1 satisfy

    A_k G >= B_G-A alpha,    B_G>=0                 (O1)

at every live source in O, where A>=0. All receivers in O1 are the actual
global field values. In a native application G=exp(-alpha F/2), F>=0,
and B_G is the complete exponential convex-chain birth. Every field and
source domain is fixed before the approximation passages below.

For each r choose any positive quadratic Q(r), continuous in r, with

    Q(r)>=m_* q_min I,    m_*>0, q_min>0.          (O2)

No time-transport identity or derivative of Q is used in this theorem.
Set p_r(z)=z^T Q(r)z/2,

    Gamma_r=conv(p_r-G_r),    U_r=p_r-Gamma_r,
    W_r=U_r-G_r>=0.

Let kappa_(r,z) be a Borel attained active contact representation, with
mean z. Define its quadratic variance

    V_Q(r,z)=(1/2) int (y-z)^T Q(r)(y-z) kappa_(r,z)(dy).

The exact contact identity is

    int G(r,y) kappa_(r,z)(dy)-G(r,z)
       =W_r(z)+V_Q(r,z)>=0.                       (O3)

Contact receivers used as live restarts must lie in O. A reset landing
outside O instead causes an immediate TRUE exit; its actual G(r,y) is
retained and frozen. No conditioning on a favorable contact subset is
allowed, because that would destroy the barycenter and O3.

## 2. Literal finite hybrid construction

Fix arbitrary deterministic times 0<=r_1<...<r_N<=T, N finite. Start
from a probability or subprobability initial law. Between reset times
evolve with the ORIGINAL row and drift until the first source exit. At
r_j, if still alive immediately before that time, sample the entire
contact kernel kappa_(r_j,Z_(r_j-)); otherwise do nothing. A source exit
from either an original jump or a reset is absorbing, with the true field
value frozen. Let tau be this exit time capped at T.

At a fixed classical stage this construction can first be performed with
the finite-activity original annulus |w|>epsilon, retaining the full large
tail. Its bounded source-region jump rate and Borel intensity permit the
ordinary thinning construction on each finite segment. Finite many
measurable contact restarts preserve this construction. The small-mark
source error is at most eta_epsilon on fixed source compact subsets,
with eta_epsilon->0 at fixed alpha and classical field, by the local C2
bound and increment evenness. Thus O1 holds for the truncated generator
with A alpha replaced by A alpha+eta_epsilon and the SAME full B_G.

Alternatively any given original law satisfying stopped Dynkin for these
classical fields may be used directly. The estimates below do not assume
existence, uniqueness, or measurable-row stability of an unspecified
infinite-activity limit. The first proved statement is the finite hybrid
and its uniform prelimit ledger. All full-source passages follow the
established fixed-field order, with eta_epsilon chosen small before alpha
is sent to zero.

## 3. One ledger pays every reset and every original segment

Write

    D_0=E[1-G(0,Z_0)],
    D_alpha=D_0+(A alpha+eta_epsilon)T.

Summing stopped Dynkin over the original segments, and then conditioning
on the pre-reset states, uses O3 to give

    E[1-G(tau,Z_tau)]
      + E int_0^tau B_G(r,Z_r) dr
      + E sum_(j: r_j<=tau, alive before r_j)
                  [W_(r_j)(Z_(r_j-))+V_Q(r_j,Z_(r_j-))]
       <= D_alpha.                               (O4)

An exit caused by a reset is INCLUDED in this sum. Its expected field
gain is computed before learning whether that contact is inside O. This
is essential: deleting exit contacts would invalidate O3 and O4.

All terms on the left are nonnegative. The same bound holds at every
intermediate time with that time's true stopped value, including immediately
before and after each reset. In particular it is uniform in the reset
count N and in its mesh size. No time derivative of the contact selection
appears.

If the initial native height satisfies E F(0,Z_0)<=C_H, then
D_0<=alpha C_H/2. Choosing eta_epsilon<=alpha gives D_alpha<=C alpha
with C depending only on C_H,A,T. The full birth is therefore paid on
the actual original segments, not on a changed-row substitute. For a
native exponential, Gamma_k(G)<=4B_G also gives

    E int_0^tau Gamma_k(G)(r,Z_r) dr <=4 D_alpha.  (O5)

If the exact native equality is available with two-sided bounded original
source, then the absolute original drift of G is paid as well. This last
corollary requires that equality and is not inferred from O1 alone.

## 4. Total contact quadratic variation is uniformly small

Let Delta_j be the sampled phase displacement at the j-th performed
reset, and zero if it is skipped. The entire contact kernel is sampled,
so

    E[Delta_j | information immediately before reset j]=0.

Moreover O2 and O4 imply

    E sum_j |Delta_j|^2 <= 2 D_alpha/(m_* q_min).    (O6)

Thus the accumulated reset displacement M_n=sum_(j<=n) Delta_j is a
square-integrable discrete martingale and Doob's inequality yields

    E max_(n<=N) |M_n|^2 <=8 D_alpha/(m_* q_min).  (O7)

The affine drift can be included exactly. Define

    R_t=sum_(j: r_j<=t wedge tau) exp[C(t wedge tau-r_j)] Delta_j.

With skipped increments zero, exp[-C(t wedge tau)]R_t is the stopped
martingale with increments exp(-C r_j)Delta_j. Hence

    E sup_(t<=T) |R_t|^2 <= C_(C,T,m_*) D_alpha/q_min. (O8)

If q_min=alpha^a, 0<a<1, and D_alpha=O(alpha), then the entire accumulated
contact-reset perturbation tends to zero in this L2 maximal norm, uniformly
over every finite deterministic mesh. This improves a one-time geometric
contact displacement to a source-paid pathwise reset resource.

The conclusion concerns the extra reset martingale ONLY. Removing R_t
from the hybrid path leaves the original jump intensities evaluated at
the HYBRID source, generally not at the displaced path. Measurability
of k does not justify replacing these evaluations. Therefore O8 is not
a coupling or stability theorem between the hybrid and an untouched
original process, even though the drift contribution is treated exactly.

## 5. Original height and true exits

For G=exp(-alpha F/2), F>=0, O4 gives at every true stopped time

    P(F(tau,Z_tau)>H)
       <= D_alpha/[1-exp(-alpha H/2)].             (O9)

For every fixed H and alpha H<=1, this is at most C D_alpha/(alpha H).
Consequently D_alpha=O(alpha) preserves a structural finite unscaled
height tail uniformly in the finite reset count. It does not by itself
bound the entire unscaled mean when receiving heights have no floor.

If, in addition, G>=c_*>0 on every relevant live and exit/reset receiver,
then -log G<=(1-G)/c_* gives the stronger bound

    E F(tau,Z_tau)<=2 D_alpha/(alpha c_*).         (O10)

The floor is an explicit extra premise and must be verified on the
actual receiving domain. Native polynomially expanding contact domains
must be selected before the fixed-alpha classical-stage passage. No
bounded receiving-height premise was used for O4--9 themselves.

## 6. What this provides, and what it does not

The hybrid retains full original source/energy on every original segment,
preserves a structural finite-height tail, and allows arbitrarily many
finite genuine contact resets at total quadratic cost O(alpha/q_min).
These statements are compatible with passing to suitable subsequences
only after their law, coefficient evaluation, source and exit identities
are verified. An arbitrary weak limit must not be relabeled as the
original martingale problem.

The periodic-stripe mechanism remains a stress test. Fine barycentric
snapping can preserve microscopic labels with a vanishing reset quadratic
cost when its visited contact-near source is small. Its FULL original
source away from those visited regions is large. Thus O4--10 alone do
not establish communication or a native-feature modulus; they specify
an honest additional family of source-paid laws on which a communication
argument could be attempted.

The next question is whether the full source hypothesis, valid even on
regions these hybrids do not visit, supplies a quantitative comparison
or overlap for such source-paid reset laws. A small martingale displacement
without such a comparison is insufficient.
