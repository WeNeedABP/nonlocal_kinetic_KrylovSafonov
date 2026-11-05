# Independent reconstruction: interior posterior energy from an absorbed record

Date: 2026-10-26. Reviewer/reconstructor:
`/root/alternative_analysis/flatness_independent`.
Status: conditional auxiliary proof reconstructed independently from the
route proposed by `/root/alternative_analysis`; not yet an audit of its
forthcoming frozen candidate. The receiving absolute-continuity premise
below is explicit and is being checked separately by `/root`.

## APR1. Precisely needed setting

Fix the concrete phase-Markov SCI law and stop its observed state at the
first geometric exit from an open alive region. Before exit, the observed
state Y_r is the current phase Z_r. At exit, replace it by an absorbing
record containing the exit time and actual phase data needed to evaluate
the stopped original solution. The record contains no initial label I.
The common transition and stopping rule are independent of I.

The resulting state Y is Markov: before exit use the original phase
transition with its prescribed stopping/record map, and after exit keep
the record fixed. One may keep an auxiliary full phase and canonical
clock running after exit; this does not alter Y, and ensures that every
finite clock annulus still has its deterministic Poisson rate.

Let I in [0,1], eta_r(Y_r)=E[I|Y_r], and R(r)=E eta_r(Y_r)^2.
On the alive region, write its subprobability and I-colored densities as
p_r and q_r, with eta_r(z)=q_r(z)/p_r(z) where p_r>0. Extend the ratio
arbitrarily on the remaining alive set. At positive times these
densities exist by domination by the full SCI phase density.

For each finite canonical annulus A, denote its constant rate by
lambda_A and its normalized actual endpoint channel, restricted to
receiving states that remain alive, by M_r. It is substochastic.
The extra hypothesis needed by the proof is

    M_r^* p_r is absolutely continuous with respect to p_r dz
                                                for a.e. r>0. (APR1.1)

This is a support condition, not a quantitative density bound. For a
velocity-only exit region, positivity of each nonempty alive velocity
fiber suffices. The present reconstruction does not prove that positivity.

## APR2. Killed no-annulus continuity and three attached labels

Let Q_(r,u) be the normalized no-A-event transition killed on geometric
exit:

    Q_(r,u)g(z)=e^(lambda_A(u-r))
       E_z[1_(no A event in (r,u]) 1_(alive at u) g(Z_u)].

Q is a substochastic transition. Its interlacing follows from the same
actual marked SCI construction as OPE; no independent rough law is
solved. It acts contractively on L1 densities.

For one fixed L1 input supported inside the alive open region, Q has
diagonal strong L1 continuity, uniformly in the starting physical time.
Indeed the un-killed no-A transition has this property by OPE. The
additional lost L1 mass is bounded by the exit probability integrated
against the input. For velocity killing, on sources at least distance
rho from the velocity boundary the SCI maximal bound gives exit
probability at most C d rho^(-sigma). Split the input into that set and
its boundary layer, whose L1 mass tends to zero with rho. This proves
the assertion. More general geometric killing requires the analogous
short-time interior exit bound; it must not be assumed without checking.

Fix r and attach the three nonnegative source labels

    g_0=p_r,   g_1=p_r eta_r,   g_2=p_r eta_r^2.

Their normalized endpoint densities on exactly one A event and with
start/end alive are

    a_d^j=(1/d)int_r^(r+d)
                  Q_(u,r+d)^* M_u^* Q_(r,u)^* g_j du. (APR2.1)

Their common event weight is lambda_A d e^(-lambda_A d). Killing is
already in the kernels, so these densities need not have mass one.
The attached source labels in (APR2.1) are not recomputed at the event.

At a common full-measure set of times, strong L1 measurability of the
contraction M_u, norm-Lebesgue differentiation on a countable dense
input family, and the diagonal continuity of Q imply

    a_d^j -> M_r^*g_j in L1,  j=0,1,2.                (APR2.2)

Exactly as in OPE, inserting the fixed limiting middle input handles
the varying input to the outer Q. The countable-dense-set argument
permits the actual r-dependent g_j at every remaining good time.

## APR3. Direct finite-step Pythagoras avoids dead-state differentiation

The Markov identity is exact on the complete observed state:

    R(r)-R(r+d)=E|eta_r(Y_r)-eta_(r+d)(Y_(r+d))|^2.

Restrict its nonnegative right side to trajectories with start/end
alive and exactly one A event. Therefore

    [R(r)-R(r+d)]/d
      >=lambda_A e^(-lambda_A d)
         int[a_d^2-2 eta_(r+d) a_d^1+eta_(r+d)^2 a_d^0]. (APR3.1)

No entropy derivative is taken on the absorbing record, which may be
singular and may gain new mass at boundary times.

The killed density evolution gives p_(r+d)->p_r and q_(r+d)->q_r in
L1. Along any sequence choose a subsequence with a.e. convergence.
Then eta_(r+d)->eta_r on {p_r>0}. By (APR1.1), this set carries the
limiting endpoint density M_r^*p_r. Since 0<=a_d^j<=a_d^0 and all three
converge in L1, bounded dominated convergence plus the L1 errors passes
every term of (APR3.1) to its limit. Subsequence uniqueness gives the
full limit of the right side.

That limit, by adjoint pairing, is exactly

    lambda_A int p_r(z) M_r(z,dz')|eta_r(z')-eta_r(z)|^2. (APR3.2)

It contains only jumps whose actual endpoint remains alive. The receiving
support condition is the precise reason the ratio at r+d can be
replaced by the ratio at r; no uniform lower bound for p_r is used.

## APR4. BV integration and full interior kernel

R is nonincreasing by Markov data processing. At almost every time its
derivative exists, and (APR3.1)--(APR3.2) bound -R' below by the annular
interior energy. Its singular derivative is nonpositive. Hence

    int_s^t int p_r(z) K_A(r,z,w)
      1_(z+(0,w) alive)|eta_r(z+(0,w))-eta_r(z)|^2 dw dz dr
                                             <=R(s)-R(t). (APR4.1)

Exhaust nested clock annuli on the SAME absorbed law and posterior.
Monotone convergence yields the full interior physical jump kernel.
The ratio version on receiving null sets is harmless by (APR1.1).
No equality with total information loss is asserted; exit information
loss and any singular loss may remain in the favorable remainder.

## APR5. Why the absorbing record can remove the exit-probability floor

For binary I with R(0)=EI, suppose the actual stopped original solution
F_r is a function of the observed state Y_r: it equals the current
solution while alive and its actual retained exit value on the record.
If its original stopped near-extremal estimate gives

    E|I-F_r|<=delta,

conditional expectation minimizes squared error, so

    EI-R(r)=E Var(I|Y_r)<=E|I-F_r|^2<=delta.           (APR5.1)

There is no P(exit) term because the exit solution value is still
observed, and the record does not reveal I itself. Thus (APR4.1) from
zero has an O(delta) budget if (APR1.1) and the concrete stopped estimate
are established. This does not supply spatial overlap or a full target
regularity theorem; it resolves the energy step conditional on the
stated alive receiving-support property.
