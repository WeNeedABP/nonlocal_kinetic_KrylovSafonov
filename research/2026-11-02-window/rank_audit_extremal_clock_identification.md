# Independent audit: extremal flow identifies the intrinsic clock

Date: 2026-11-02. Auditor: /root/rank_source.
Source: `root_extremal_flow_clock_identification.md`, candidate
`bc7829c9deadb76485462f9df39aed3e180bc43a`.
Verdict: NO_GAP_FOUND under its explicit DU, fixed Borel-feedback,
intrinsic-segment and finite-L2 hypotheses. The companion EOS proof
supplies an independently auditable route to DU on a replacement
whole-graph component. No Borel-right family is assumed in this audit.

## 1. Source cancellation is an actual fixed-row calculation

For a stopping time tau in any enlargement preserving the phase
martingale problem, both H and Hbar=E[H|tau,Z_tau] are measurable at
tau. Optional stopping therefore gives the sourced forward equations
for E[H 1_(tau<=t)delta_Zt] and E[Hbar 1_(tau<=t)delta_Zt]. Their sources
are identical, because the source test is a function of (tau,Z_tau).
Both positive marginals are bounded by mu_t.

After subtraction, the source atoms cancel, including a possible atom
at zero. The difference is zero-initial and has an absolutely
continuous pairing with every smooth core test. Its domination by
mu_t upgrades this to weak continuity. Thus DU applies. The equation
would not close after H-weighting for a merely adapted row; the
candidate correctly demands an actual deterministic-feedback
martingale problem before this step.

## 2. The full-future upgrade is justified

At each deterministic time, the same argument holds for every bounded
test measurable in the enlarged past, so it gives the ordinary Markov
conditional identity in that enlargement. For deterministic
t_1<...<t_n after tau, condition successively at t_(n-1),...,t_1.
Each continuation expectation is a Borel function of the present
phase state. ECI3 then handles the first observation after tau.
For a random birth time, split according to the first observation
time after tau; observations before tau are the fixed cemetery symbol.

This proves equality for rational-time cylinders of the killed-before-
birth future path, jointly with tau. Such cylinders determine the
cadlag future Borel sigma-field. It therefore applies to a bounded
Borel functional of the entire future segment, not just a single
future state. EOS6--7 provide a second, explicit proof via uniqueness
of dominated born-path measures. Neither proof needs a common
transition kernel at every off-support state.

The extra selection coin can be included in H. Thus for a mixed
stopping rule its two sampling mechanisms have the same full future
conditional law on their phase-state overlap. This is stronger than
an ordinary-time germ statement, and it is the property the clock
argument actually uses.

## 3. The inverse-clock source has the stated domination

State restriction by 1_(a<=n) preserves continuity, adaptedness and
the intrinsic segment property of A. It gives A^n<=A and mean phase
measure a_n m, with 0<=a_n<=n. The bounded-rate time clock B^n is
continuous and intrinsic as well.

An independent uniform level U in [0,L], revealed initially, makes
the inverse level of A^n a stopping time. Continuous Stieltjes change
of variables gives exactly the level-truncated clock phase measure
in ECI6, including its factor 1/L. Levels not reached give cemetery
mass. The distinction between < and <= has zero uniform-level mass.
That source is dominated by n m/L.

An independent uniform ordinary time has phase law m/T. Mixing the
two rules with an independent initial coin preserves the phase
martingale problem. The future-path result in section 2 makes the
clock-sampling kernel equal to the ordinary-time kernel almost
everywhere for the clock's source measure. The clock may itself be
singular in time at this stage; that was not excluded prematurely.

## 4. Energy, unbounded future tails, and the two limits

Fix r>0 and n. The future functional used is

                      F_t=C^n_r-C^n_t.

It is a Borel function of the phase segment [t,r] because both A^n
and B^n have the intrinsic segment property. In particular it is
NOT the future of min(A^n,L), which would carry unpaid past-level
information. This distinction in the candidate is essential.

The absolute bound |F_t|<=A_r+nT and E A_r^2<infinity give

 E integral_0^r |F_t|dA^n_t
                         <=E[(A_r+nT)A_r]<infinity.

The ordinary-time conditional U_C also has finite L1(m) norm. Since
a_n<=n, it has finite L1(a_n m) norm directly:

 integral |U_C|a_n dm
             <=n integral E[|F_t| | t,Z_t]dm
             <=n r E[A_r+nT]<infinity.

Thus bounded future truncations pass on both sides. The candidate's
alternative positive/negative truncation argument gives the same
conclusion. For L increasing, the mean level-truncated clock measures
increase to a_n m. On the actual-clock side the tail is bounded by
E[(A_r+nT)A_r 1_(A_r>=L)], which tends to zero. On the state side
the preceding L1(a_n m) bound justifies signed dominated convergence.
The common ordinary-time conditional U_C is independent of L.

For continuous signed finite variation C^n starting at zero,

 (C^n_r)^2=2 integral_0^r(C^n_r-C^n_t)dC^n_t

is the exact Stieltjes square identity. Every term is integrable
because Var(C^n)<=A_r+nT. Subtracting the two clock integrals yields
E(C^n_r)^2=0. Rational r and continuity give indistinguishability on
the interval. Finally the restrictions {a<=n} increase to full clock
mass: any exceptional m-null infinite/undefined-density set has zero
mean A mass by the assumed phase-measure identity. Monotone convergence
then gives dA=a(t,Z_t)dt simultaneously in time.

## 5. Application to pressure and exact scope

The regular first-anchored partner clock is a Borel state restriction
of the intrinsic continuous weighted clock in AES/WCP. Its L2 bound
is inherited from that positive total clock. PPA's unique regular
velocity endpoint anchor and exchange symmetry give mean phase
measure p(t,R_t)dt mu_t with factor one, as independently reconstructed
in MAC. Therefore ECI pays the pathwise clock identification whenever
DU is available.

A bounded nonnegative full-partner-path mark is integrated out against
a single deterministic weighted partner law. Its first-clock segment
locality remains intact, and its clock is bounded by a constant times
the unmarked one. The same theorem therefore supports MAF's marked
factorization on the selected extreme component. Arbitrary first-path
history or future labels are inserted only AFTER pathwise clock
equality, as multiplication of equal finite measures.

The conclusion does not assert the clock identity for every original
adapted law, nor does it produce a Borel-right phase family. EOS may
replace the original law by an extreme component retaining its graph,
row and initial law, but with a different marginal curve. All partner
and source measures must be rebuilt from that component. The singular
pressure and nonlinear signed-current obligations remain separate.
