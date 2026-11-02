# Pressure-clock ages approximate the true post-source measure

Date: 2026-11-02. Author: /root/direct_contact.
Status: auxiliary construction on the EOS selected actual law; independent
review requested. It produces continuous intrinsic clocks with uniformly
bounded second moments whose characteristic measures approach the actual
post-source measure. A limit clock is obtained, but may have jumps. The
missing continuity is explicitly retained.

## PCA1. Actual clocks, source events, and immediate activity

Use the same selected scalar bounded-jump feedback law, actual annular
source, independent partners and whole ordinary graph as EOS, SCF and USP.
Let Z=(X,V). Fix a finite physical strip [0,T] and a deterministic source
interval I compactly contained in (0,T). Let N_I count the genuine source
events tau in I. Its rate is the actual constant lambda, so it has all
finite moments. All source states below are POSTjump states Z_tau.

Let A be the full conditional weighted partner clock of AES/WCP,
normalized by

 A_t-A_s=E'[sum_(s<r<=t, transverse meetings)|V_r-V'_r|].

It is continuous, increasing, adapted, has E A_T^2<infinity, and its
increments are intrinsic functions of the first phase segment. All
partners are integrated out before this clock is used. In particular,
A is not an extra random partner clock in the first filtration.

At source-almost every actual birth,

                  A_(tau+h)>A_tau for EVERY 0<h<=T-tau.       (PCA1)

Here is why the probability-mode USP conclusion suffices. On a compact
source localization, USP1 with phi=1 gives

 (A_(tau+h)-A_tau)/Delta_h -> |w|>0

in the finite source-Palm probability measure, while Delta_h is eventually
strictly positive source-almost surely. Thus the source measure of
{A_(tau+h)=A_tau} tends to zero as h decreases to zero. These events are
INCREASING as h decreases, by monotonicity of A. Each has measure zero;
countably many rational h and monotonicity prove PCA1. Exhaust the source
localizations. No pathwise rate for A_(tau+h)-A_tau is inferred.

## PCA2. Uniform pressure-age layers

For ell>0 set

 B_ell(t)=ell^(-1) sum_(tau in I, tau<t)
                  1_{0<A_t-A_tau<ell},
 D_ell(t)=integral_0^t B_ell(s)dA_s.                         (PCA2)

These are genuine history labels and clocks on the original marked
filtration. D_ell is continuous and adapted, but is not claimed intrinsic
in the phase segment. Continuity of A gives exactly

 D_ell(t)=sum_(tau in I, tau<t)
                      min{(A_t-A_tau)/ell,1},
              0<=D_ell(T)<=N_I(T).                         (PCA3)

The open endpoints in PCA2 cause no error: a continuous increasing clock
assigns zero Stieltjes mass to a single prescribed clock level.

PCA1 implies that the ell-sized layer after each true birth shrinks to
that birth in PHYSICAL time as ell decreases to zero. Therefore, for
bounded continuous f on physical time and phase,

 integral f(t,Z_t)dD_ell(t)
                    ->sum_(tau in I) f(tau,Z_tau)           (PCA4)

pathwise and in expectation. Right continuity of the actual phase path
is essential: the limit is postjump, not prejump. Domination is by
||f|| N_I(T). In particular the characteristic measures nu_(D_ell)
converge narrowly to

 beta_src^I=E sum_(tau in I) delta_(tau,Z_tau).               (PCA5)

At every deterministic t, D_ell(t)->N_I(t) in L2, since the constant-rate
source has no deterministic-time atom. This assertion includes the
endpoints after the stated buffering.

## PCA3. State projection produces intrinsic continuous clocks

Write nu_A=E[delta_(t,Z_t)dA_t]. Since D_ell is pathwise absolutely
continuous with respect to A, nu_(D_ell)<<nu_A. Choose the nonnegative
Borel derivative

 b_ell=d nu_(D_ell)/d nu_A,
 C_ell(t)=integral_0^t b_ell(s,Z_s)dA_s.                    (PCA6)

Then C_ell is continuous, adapted and intrinsic in the phase segment;
its characteristic measure is exactly nu_(D_ell). Its expectation is
at most E N_I(T), so the integral is finite almost surely. No uniform
bound or uniform integrability for b_ell with respect to nu_A is claimed.

There is nevertheless the useful uniform SECOND-moment estimate

                   E C_ell(T)^2<=4 E N_I(T)^2.             (PCA7)

To justify it without assuming C_ell is already L2, cap the density:

 c_n=b_ell wedge n, C_n=integral c_n(state)dA,
 r_n=c_n/b_ell on {b_ell>0}, zero otherwise,
 D_n=integral B_ell r_n(state)dA.

Then C_n<=nA is intrinsic and L2, D_n<=D_ell<=N_I, and their
characteristic measures are equal. For the nonnegative intrinsic future
tail F(t)=C_n(T)-C_n(t), SCF3, truncation and the state projection give

 E integral F dC_n=E integral F dD_n.                       (PCA8)

Indeed SCF3 first replaces the future tail by its common state-conditional
future expectation under A; equality of the two characteristic measures
then applies. The multiplier B_ell r_n is past measurable. This is NOT an
application of the two-intrinsic-clock equality to the history clock D_n.

The continuous finite-variation square identity and PCA8 yield

 E C_n(T)^2=2 E integral [C_n(T)-C_n(t)]dD_n(t)
                   <=2 E[C_n(T)N_I(T)].

Cauchy--Schwarz gives E C_n(T)^2<=4 E N_I(T)^2. Monotone convergence in n
proves PCA7. The same argument on any deterministic [s,t] gives

 E|C_ell(t)-C_ell(s)|^2
                  <=4 E|D_ell(t)-D_ell(s)|^2.              (PCA9)

Thus, at fixed deterministic endpoints,

 limsup_(ell->0) E|C_ell(t)-C_ell(s)|^2
             <=4{lambda |I cap(s,t]|+lambda^2 |I cap(s,t]|^2}. (PCA10)

This is a first-order time bound. It does not imply continuity of a
limiting clock. CCP's stronger bounds for A do not transfer uniformly
through the unbounded densities b_ell.

## PCA4. A possibly discontinuous intrinsic source clock exists

There is a sequence ell_k decreasing to zero and a nonnegative increasing
cadlag adapted process C, C_0=0, such that C_ell_k(t) converges weakly in
L2(P) to C_t at every deterministic t, and also weakly in L2(dt dP).
It satisfies PCA7 and PCA10 with C in place of the limits.

For precision, take simultaneous weak subsequential limits in L2 at all
rational times and T. Positivity and ordering are weakly closed. PCA10
shows that the rational limit has a unique right-continuous extension,
with no atom at any deterministic time, and agrees with its rational
values. Use the usual completed physical filtration. Monotone bracketing
by rational-time steps, together with PCA10, identifies the weak L2 time
limit and extends weak convergence to every deterministic time. The same
argument preserves phase-segment measurability of increments at fixed
intervals: these are closed subspaces of L2. Future tails C_T-C_t at all
times are obtained by rational right approximation and are Borel functions
of the future phase segment. No universal strong-Markov process or
perfection theorem for additive functionals is imported.

Its characteristic measure is EXACTLY the post-source measure:

                 E[delta_(t,Z_t)dC_t]=beta_src^I.           (PCA11)

This needs an argument because Z can jump at atoms of C. Let f be bounded
continuous on time and phase and put

 F_delta(t)=delta^(-1) integral_t^(t+delta) f(s,Z_s)ds,

extending f(s,Z_s) constantly beyond T. For each path F_delta is bounded,
continuous and absolutely continuous in t; its derivative is bounded by
2||f||/delta. It reads only the future phase. By SCF3 and the projection,

 E integral F_delta dC_ell=E integral F_delta dD_ell.        (PCA12)

For fixed delta, integration by parts and the weak L2 convergences pass
the left side to E integral F_delta dC. PCA3--4, or ordinary weak
Stieltjes convergence pathwise, pass the right side to
E sum_(tau in I) F_delta(tau). Then delta decreases to zero. Actual
right continuity gives F_delta(t)->f(t,Z_t); domination by the L1
terminal clocks proves PCA11. This future-averaging step fixes the
postjump convention rather than assuming weak clock convergence can
be tested directly by a discontinuous phase path.

The source label has disappeared from C as a path functional: C reads
the phase path, whereas N_I also reads the independent category coins.
The construction does not identify C with the phase-conditional accepted
jump count, nor prove that C is continuous.

## PCA5. The exact jump-square obstruction

The inverse-level sampling argument in SCF1 also works for an increasing
cadlag clock: a uniform level falling inside a jump interval is sampled
at that jump's POSTstate. EOS applies at this genuine stopping time.
Together with PCA11, this identifies C's future kernel with the actual
source future kernel. Future tails of C are intrinsic; future source
coins are treated in their genuine reveal order as in SCF5.

Consequently, for the cadlag difference H=C-N_I and every deterministic r,

 E H_r^2=E sum_(0<t<=r) (Delta C_t-Delta N_I(t))^2.         (PCA13)

To prove this, compare the future tail H_r-H_t against dC and dN_I using
the common phase measure and common future kernel. The expectation of
its integral against dH is zero. The finite-variation square identity is

 H_r^2=2 integral_0^r (H_r-H_t)dH_t
                           +sum_(0<t<=r)(Delta H_t)^2.

All terms are integrable by PCA7 and the source count's second moment.
If C happened to be continuous, PCA13 would become
E(C_r-N_I(r))^2=E N_I(r), exactly the nonzero reverse-compensator variance
in SCF14. It would NOT imply C=N_I.

There is already a canonical DISCONTINUOUS intrinsic source representative:
if p=j/k is the true thinning probability at each all-annular phase jump,
then P_t=sum_(annular jumps in I before t) p(t,X_t,V_(t-),Delta V_t)
has the same characteristic measure beta_src^I. Conditional on the full
phase path the source coins are independent, so

 E(N_I(T)-P_T)^2=E sum_(annular jumps in I) p(1-p).

This calibrates why an intrinsic source clock alone is insufficient.
PCA constructs C through pressure-continuous approximants, but has not
shown that their limit avoids this possible atomic boundary behavior.
No equality C=P, and no identification Delta C=p, is asserted.

## PCA6. A concrete remaining continuity criterion

For any deterministic partitions pi with mesh tending to zero,

 E sum_[s,t]in pi |C_t-C_s|^2
                         ->E sum_r (Delta C_r)^2.          (PCA14)

Monotonicity and E C_T^2<infinity justify dominated convergence. By weak
lower semicontinuity, a sufficient condition for C to be continuous is

 lim_(mesh pi->0) liminf_(k->infinity)
       E sum_[s,t]in pi |C_ell_k(t)-C_ell_k(s)|^2=0.        (PCA15)

For each fixed ell the inner partition limit is zero, since C_ell is
continuous. The required interchange of limits is unproved. The available
PCA9 bound instead permits a nonzero limit of order E N_I(T).

A continuous limit with PCA11 would give an actual continuous intrinsic
L2 clock representing the entire source phase measure. RCT and the
source/clock comparison could then be applied on all of that measure.
At present the construction supplies a precise pressure-age approximation
and an explicit jump-energy boundary, not that continuity premise. No
full source/pressure absolute continuity or target resolution is claimed.

Dependencies: USP1--2 for source activity; AES/WCP for the continuous
weighted clock and its moments; EOS and SCF3 for future independence;
SCF5 for genuine future coin chronology. All are recomputed on the same
EOS law. The new projection estimate does not require unweighted meeting
counts, CIE, or receiver symmetry.
