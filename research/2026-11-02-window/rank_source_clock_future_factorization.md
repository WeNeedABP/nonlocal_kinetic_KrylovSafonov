# Source and crossing clocks share future kernels on their phase overlap

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary theorem on the EOS extreme replacement law;
independent audit requested. The final source-reference clock assertion
requires an explicit absolute-continuity premise. No singular-pressure
or receiving entropy trace is silently promoted to ordinary time.

## SCF1. Scope and one clock kernel

Use the actual deterministic-feedback scalar law selected in EOS,
with its genuine independently marked annular source. All partners
and clocks refer to this new law. The stopped-future conclusion
EOS7--8, including its same-filtration qualification, is the only
selection input. Let Z=(X,V), and let A be a nonnegative continuous
adapted clock with E A_T^2<infinity, whose increments on an interval
are Borel functions of the first phase segment on that interval.
Write

 nu_A(dt,dz)=E[delta_(t,Z_t)(dz)dA_t].                    (SCF1)

No absolute continuity with respect to m=dt Law(Z_t) is assumed.
For an independent uniform level on [0,L], its inverse-clock stopping
rule has finite birth measure

 beta_(A,L)=(1/L)E[1_(A_t<L)delta_(t,Z_t)dA_t].           (SCF2)

Mix the rules with L=1,2,... using strictly positive summable weights.
The resulting birth measure beta_A is E[h(A_t)delta_(t,Z_t)dA_t],
where h is bounded and strictly positive at every finite A_t.
Consequently beta_A and nu_A have exactly the same null sets.

EOS7 defines a full future conditional kernel K_A(t,z) for this
mixed stopping rule. EOS8 compares every finite-level rule with it.
For any bounded past-measurable H_t and bounded Borel functional F
of (t, the actual future phase segment), integration over levels and
then L->infinity therefore give

 E integral H_t F(t,Z_[t,T])dA_t
       =E integral H_t [K_A(t,Z_t)F]dA_t.               (SCF3)

Bounded convergence is paid by E A_T<infinity. A countable determining
family makes the kernel comparison simultaneous for full future paths.
SCF3 is conditional independence of the entire future from the past
under this clock's sampling measure, given the physical time and
phase state. It is not a statement that this clock is a dt density.

More generally, any other continuous adapted clock B with nu_B<<nu_A
uses the same future kernel nu_B-almost everywhere. Compare its finite
inverse-level rules with the mixed A rule and then pass to full clock
mass as above. No bounded Radon--Nikodym derivative is necessary.

## SCF2. All weighted crossing pressure has a future factorization

Let A be the actual conditional weighted partner clock of AES/WCP,
possibly restricted by a deterministic Borel condition on the meeting
time and the two phase endpoints. Its L2 and continuity are supplied
by those results. For a bounded nonnegative Borel functional Phi of
the ENTIRE independent partner path, define

 A_Phi((a,b])
   =E'[Phi(omega') sum_(a<s<=b, retained meetings)
                                      |V_s-V'_s|].       (SCF4)

The partner is integrated out against the deterministic finite measure
Phi P'. Thus A_Phi is still adapted and intrinsic in the FIRST segment;
it need not define a new partner martingale law. Moreover
0<=A_Phi<=||Phi|| A. Hence nu_(A_Phi)<<nu_A and SCF1 applies with the
same K_A.

Applying SCF3 to A_Phi proves, under the full marked crossing measure,

 E sum |W_t| H(t,first past) Phi(partner path)
                           F(t,first future)
   =E sum |W_t| H(t,first past) Phi(partner path)
                           [K_A(t,Z_t)F].               (SCF5)

Here and below any retained meeting restriction is included in the
sums, and the factor 1/2 may be inserted on BOTH sides when using the
symmetric pressure convention. A monotone-class argument shows that
the first future is independent of the joint first past and entire
partner path, conditional on its own phase endpoint.

For an exchange-symmetric retained crossing set, apply this argument
also to the second endpoint. Then the two future phase continuations
are a conditional product given the two phase endpoints and the pair
of past segments. Explicitly, for bounded F_1,F_2 and a bounded pair-
past function H,

 integral H F_1(first future)F_2(second future)dLambda
   =integral H [K_A(t,Z_t)F_1]
                    [K_A(t,Z'_t)F_2]dLambda.            (SCF6)

In the first application of SCF5 the second future is part of the
entire partner mark. In the second application K_A(t,Z_t) is already
a pair-past/state function. This proves the product without assuming
that one-time marginal identities determine a pair path law.

SCF5--6 cover regular off-anchor and singular pressure as well as the
regular anchored part, provided the stated finite clock moment holds.
They identify FUTURE continuations. They do not identify the first
PAST bridge with its ordinary-time bridge on an off-graph phase set.

## SCF3. The actual annular source has its own common phase kernel

Let tau_j be the enumerated actual annular births. Each is a stopping
time in the same marked filtration. Mix their indices with positive
summable initial weights, sending indices beyond the actual finite
count to the cemetery. The mixed birth measure is equivalent to

 beta_src(dt,dz)=E sum_j delta_(tau_j,Z_(tau_j))(dt,dz).   (SCF7)

Its conditional future kernel K_src is therefore common to every
source index, by EOS8. For any bounded source-past test H_j,

 E sum_j H_j F(tau_j,Z_[tau_j,T])
    =E sum_j H_j [K_src(tau_j,Z_(tau_j))F].              (SCF8)

The count has finite moments. One may first sum only j<=N, whose alive
born-path occupation is bounded by N mu_t, and invoke EOS6 directly;
monotone or dominated convergence gives the displayed assertion.

In particular the ENTIRE actual source future factors from the
pre-source history and the mark, given the postjump phase state.
This is an identity for the actual source-Palm law; it does not insert
a different future process. Its birth state is the postjump phase
(tau,X_tau,V_(tau-)+w), not the old graph phase.

Mix the source-index rule with the inverse-clock rules in SCF1.
On the component of nu_A absolutely continuous with respect to
beta_src, the kernels K_A and K_src coincide. Thus any such pressure
component has the same future continuation as the actual postjump
source at the same phase state. The source's past bridge need not be
the pressure clock's past bridge.

## SCF4. Precisely which regular off-anchor part is paid

For the regular pressure component write Pi_ac=p(t,m)dt dm. PPA and
the ECI/MAF anchor identify its ordinary endpoint u(t,x) and its
off-endpoint probability Q_off(t,x,dv). The off-first clock's mean
phase measure is, with the already checked orientation factor one,

       p(t,F_t(x))dt mu_t^X(dx)Q_off(t,x,dv).           (SCF9)

For an actual source annulus with positive density gamma(w), its
postjump phase measure is

       beta_src=dt mu_t^X(dx)gamma(v-u(t,x))dv.          (SCF10)

The velocity-absolutely-continuous part of Q_off restricted to the
open source annulus is therefore covered by SCF3. Multiple genuine
annuli can be treated countably. This statement does NOT prove that
Q_off has a velocity density, nor that singular pressure has its base
measure dominated by dt mu_t^X. The complementary phase-singular
clock measure remains unpaid by this comparison.

## SCF5. A continuous clock compared with source jumps is a reverse compensator

Suppose an intrinsic continuous clock A satisfies the EXTRA premise

                    nu_A=a beta_src.                   (SCF11)

State-cap at a<=n, writing a_n=a 1_(a<=n),

 A^n_t=integral_0^t 1_(a(s,Z_s)<=n)dA_s,
 B^n_t=sum_(tau_j<=t) a_n(tau_j,Z_(tau_j)).             (SCF12)

Null or infinite values of a can be discarded using SCF11. Then A^n
is continuous, B^n is a genuine finite source-jump clock, and both
are L2: A^n<=A and B^n<=n N_src. Their mean phase measures agree.

The future source markings also have a common conditional kernel.
In ABR's actual construction the independent thinning coins are
revealed only at their jumps. Conditional on a future phase segment,
the still unrevealed future coins have their independent product law;
the rule retaining each jump is the deterministic Borel feedback
thinning rule. Thus EOS's phase-future comparison extends to the
marked future needed to read the increments of B^n. This is a
conditional-law identity for the attached actual markings.

More explicitly, enumerate the phase jumps in the fixed source
annulus, which has finite activity on the finite horizon. Conditional
on the entire phase path, the coins in this enumeration are independent
uniform variables. At any actual stopping rule in the revealed-coin
filtration, the number of revealed annular coins is a stopping index
for this sequence together with the phase information. The unused
coins retain their independent product law, independent of the
revealed past. Applying this first to finitely many future annular
jumps and then to their full almost surely finite enumeration proves
the marked-future extension. Coins are not revealed prematurely in
the physical filtration.

SCF3 and SCF8 therefore imply, for any bounded marked-future test F,

 E integral F(t,future)dA^n_t
                 =E sum_j a_n(tau_j,Z_(tau_j))F(tau_j,future). (SCF13)

The future convention at a source is strictly AFTER its current
jump, with its postjump phase included as the initial state. Thus,
for C^n=A^n-B^n and a deterministic r, the intrinsic future tail is
C^n_r-C^n_t. Truncation and L2 justify using this unbounded test in
SCF13. The cadlag finite-variation square identity gives

 E(C^n_r)^2
   =2 E integral_0^r (C^n_r-C^n_t)dC^n_t
                         +E sum_(tau_j<=r) a_n(tau_j,Z_(tau_j))^2
   =E sum_(tau_j<=r) a_n(tau_j,Z_(tau_j))^2.            (SCF14)

The jump-square term is essential. Unlike ECI's comparison of two
CONTINUOUS clocks, this does not imply A^n=B^n.

More generally SCF13 tested against a bounded future event after a
fixed time t gives

 E[(C^n_t-C^n_s) H(future after t)]=0,  s<t.            (SCF15)

Since C^n_T-C^n_t is itself an intrinsic marked-future functional,
(B^n_T-B^n_t)-(A^n_T-A^n_t), read in decreasing physical time, is a
square-integrable martingale in the future filtration. In this exact
sense A^n is the continuous reverse compensator of the source clock
B^n on this phase component.

For a right-continuous reversed-time version, at reverse time r use
B^n_T-B^n_((T-r)-) and A^n_T-A^n_((T-r)-). The left limits are
necessary for the source-jump term. At every deterministic physical
time the source has no atom, so this modification leaves all displayed
expectation and martingale identities unchanged. The usual completed
reverse filtration and this right-continuous modification give the
standard cadlag martingale formulation.

## SCF6. Consequence and outstanding obstruction

EOS supplies full future-kernel identities at actual source and
pressure clocks, including singular clocks. It can compare a pressure
clock to genuine jump births on their actual PHASE overlap. Under the
additional absolute-continuity premise SCF11 it yields the reverse
compensator identity, with its explicitly nonzero quadratic term.

It does not turn a postjump phase source into an old ordinary phase
source. It does not identify past source-age labels at an off-anchor
pressure point with an ordinary conditional mean. In particular the
signed secant denominator and receiving entropy derivative remain.
An executable next step is to test whether the off-endpoint phase
measure has a sufficiently large source-absolutely-continuous part,
or to use SCF13 with a concrete source-age martingale commutator.
No such phase absolute-continuity theorem is asserted here.

Dependencies: EOS 3f0538e8451315384d70d951d44146c414594a29;
AES/WCP and their audits; ABR 4d4f9291a57051fc464e5a233690f50d94c014b7;
ECI and MAF for SCF4 only. All files are in this research window.
