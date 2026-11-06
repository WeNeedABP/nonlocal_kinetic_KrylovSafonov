# Finite velocity interventions retain a nearly determined binary label

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: auxiliary consequence proved below; independent audit requested.
This supplies changed-law energy budgets explicitly. It does not prove
spatial overlap or the full kinetic Holder target.

Input: BPE, `backward_posterior_predictor_energy_20261026b.md`. Fix its
ONE SCI transition S and one bounded terminal observable 0<=phi<=1 at
time t. Set h_r=S_(r,t)phi for r<t. BPE2 proves continuity before t;
BPE3 identifies the full original jump energy of h on every actual
continuation, with no derivative estimates.

## FRP1. Any new initial law pays its own energy

At deterministic time a<t start with ANY joint law of binary I and
phase Z_a, then run fresh actual SCI drivers independent of this initial
record. Define

    e_a=E|I-h_a(Z_a)|.

For a<=r<=b<=t, boundedness and the actual martingale property give

    E|I-h_r(Z_r)|=E[I+(1-2I)h_r(Z_r)]=e_a.            (FRP1.1)

The jump-square argument of BPE, applied to this new law, gives

    E int_a^b Gamma_K(h_r)(Z_r)dr
      <=E[h_b(Z_b)^2-h_a(Z_a)^2]
      <=E[h_a(Z_a)(1-h_a(Z_a))]
      <=e_a.                                         (FRP1.2)

The last inequality is pointwise for I=0 or 1. No comparison between
the new occupation and the original posterior law is made. At b=t,
h_t=phi and the same argument applies by bounded martingale convergence.

## FRP2. One random reset in a block

Let U_r(z,dz') be a common phase-only Markov reset kernel that retains
position and changes only velocity. Assume that for every bounded Borel
g and every source state,

    int |g(z')-g(z)|^2 U_r(z,dz')<=C Gamma_(K_r)(g)(z). (FRP2.1)

An identity atom is allowed; it contributes zero. All coefficients and
the reset kernel are independent of the hidden label I.

On a block [a,b] of length L>0, choose an independent uniform time tau.
Run the actual process until tau, perform U_tau, and then run fresh
actual SCI drivers from its new phase through b. The time is chosen
independently of both the initial record and the pre-reset driving
path; the reset endpoint uses a fresh independent mark.

The expected error changes only at the reset, by the exact amount

    E[(1-2I)(h_tau(Z_tau^post)-h_tau(Z_tau^pre))].       (FRP2.2)

Indeed (FRP1.1) before the independent time and after its actual endpoint
preserves the error. To estimate (FRP2.2), sample the entire unreset
actual block first, then sample tau. Cauchy--Schwarz, (FRP2.1), and
(FRP1.2) yield

    E|h_tau(Z_tau^post)-h_tau(Z_tau^pre)|
      <=[C/L E int_a^b Gamma_K(h_r)(Z_r)dr]^(1/2)
      <=sqrt(C e_a/L).

Thus the actual modified law at the block end satisfies

    e_b<=e_a+sqrt(C e_a/L).                            (FRP2.3)

This is a statement about a changed path law, proved from its own
starting error and its own original-kernel occupation energy. It does
not charge later reset paths to the untouched original occupation.

## FRP3. Useful resets satisfying the domination

For an independent velocity increment with density rho_a supported in
B_a and bounded by A a^(-d), one has C=A a^sigma/lambda.

A complete velocity refresh can also be used without a source-tail
error: if |v|<=R_0 replace v by an independent uniform point of B_R;
if |v|>R_0 leave v unchanged. The nontrivial increment density is at
most |B_R|^(-1), supported where |w|<=R+R_0. Therefore (FRP2.1) holds
globally with

    C=(R+R_0)^(d+sigma)/(lambda |B_R|).               (FRP3.1)

The identity branch outside B_(R_0) costs no label error. Any later
overlap argument must still account for how much mass actually takes
the refreshing branch; this note does not assert that all particles do.

## FRP4. A finite sequence is quantitatively paid

Partition [s,t] into m deterministic blocks of positive lengths L_j.
On block j perform the preceding independently timed reset with
constant C_j. After each block the current joint law becomes the next
initial law. Recursively put

    E_0=e_s,
    E_j=min(1,E_(j-1)+sqrt(C_j E_(j-1)/L_j)).           (FRP4.1)

Induction using FRP1--2 proves that the final modified law obeys

    E|I-phi(Z_t^modified)|<=E_m.                       (FRP4.2)

For each FIXED finite m and fixed positive block lengths/constants,
E_m tends to zero as E_0 tends to zero. An explicit coarse bound is

    E_m<=A_m E_0^(2^(-m)),
    A_0=1,
    A_j=(1+sqrt(C_j/L_j))sqrt(A_(j-1)).               (FRP4.3)

To check it, use 0<=E_(j-1)<=1 and
E_(j-1)+sqrt(C_j E_(j-1)/L_j)
 <=(1+sqrt(C_j/L_j))sqrt(E_(j-1)).
The number of resets cannot be sent to infinity while retaining a
uniform vanishing conclusion from this bound.

If phi=eta_t is the actual terminal posterior of a binary initial label
on the original phase-Markov law, the initial error for any original
starting time s is exactly

    E_0=E|I-h_s(Z_s)|=2(EI-R(t)).                     (FRP4.4)

This follows from the original Markov conditional means and is distinct
from assuming that a reset law has the same posterior. Under the
near-extremal application, the right side is bounded by twice the
original deficit plus its separate geometric exit-probability term.

## FRP5. Concrete gain and unresolved dynamic issue

The construction proves robustness of almost-perfect binary-label
prediction under any fixed finite sequence of these actual velocity
interventions. The original transition runs between all interventions;
no free-transport replacement, Lebesgue domination of receivers, or
Gaussian-coarse information sign is assumed.

If one could show that the terminal phase laws of the two modified
binary branches have a structural common part, (FRP4.2) would give a
quantitative contradiction for sufficiently small E_0. Such overlap
has NOT been proved here. Both complete refresh and velocity kicks
retain position at the intervention itself, and rough subsequent
evolution need not commute with a spatial smoothing kernel. A pictured
ballistic crossing or Wasserstein closeness is insufficient. The new
fact is that a fixed finite intervention design can now be tested
without leaving an unpaid changed-law occupation budget.
