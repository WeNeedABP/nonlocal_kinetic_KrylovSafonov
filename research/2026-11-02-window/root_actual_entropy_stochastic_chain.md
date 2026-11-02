# A universal stochastic identity for actual cumulative entropy and weighted meetings

Date: 2026-11-02. Author: `/root`; the mollified identity and limit
were independently reconstructed during derivation by `/root/signed_current`
and `/root/rank_source`. Status: complete auxiliary proof, frozen written
audit requested. No unweighted crossing count or BV rank path is assumed.

The new point is a labeled actual weighted-clock identity. For eta=1
its directional scalar structure is already present in the inherited
ADS convex-potential semimartingale lemma. The argument here handles
every compact smooth velocity entropy and identifies its clock with
the actual partner meeting measure supplied by WCP. It does not prove
that either individual entropy primitive has bounded variation.

## AES1. Scope and exact statement

Use the scalar bounded-jump actual kinetic martingale law of WCP/PPA.
On a buffered deterministic compact interval [a,b], X is continuous,
X'=V, and V is a cadlag pure-jump martingale with bounded predictable
bracket density. Its even stable-comparable row retains the global
small-mark floor used by WCP. Assume the inherited finite first
position moment and E sup_[a,b]|V|^6<infinity. Spatial marginals
mu_t are nonatomic at every time on this interval. The row may depend
on the actual past. No whole graph is needed for AES1--AES5.

For eta in C_c^2(R), define the deterministic physical cumulative
functions, with the source defined for almost every t,

    U_eta(t,x)=E[eta(V_t) 1_(X_t<=x)],
    G_eta(t,x)=E[(L_t eta)(V_t) 1_(X_t<=x)].             (AES1)

The random history-dependent generator inside the second expectation
is the actual one. It is not replaced by an unrelated state kernel.
Set the continuous adapted primitive

    P_eta(t)=U_eta(t,X_t)-U_eta(a,X_a)
                                  -integral_a^t G_eta(r,X_r)dr. (AES2)

Let an independent full actual copy have (X',V'). Define the conditional
weighted clock

    Z_eta(t)=E'[sum_(a<r<=t, X_r=X'_r, V_r!=V'_r)
                    |V_r-V'_r| eta(V'_r) | full first path].   (AES3)

For each fixed eta, outside one null set of first paths, all t in [a,b]
simultaneously satisfy

    Z_eta(t)=V_t P_eta(t)-integral_a^t P_eta(r)dV_r-P_(v eta)(t).
                                                               (AES4)

Both sides have continuous versions. For eta>=0, Z_eta is increasing;
in general its total variation is at most ||eta||_infinity Z_1(b).
For every 1<=p<6 its total absolute mass has finite p moment. The
statement also holds for eta=1, with v eta=v, under the same moment
scope and L1=L(v)=0.

The integral in AES4 is an ordinary predictable stochastic integral.
P_eta is bounded and continuous, hence predictable; it need not be BV
or a semimartingale. AES4 must not be abbreviated as an ordinary
Stieltjes chain rule for dP_eta.

## AES2. Uniform cumulative convergence from ordinary nonatomicity

The family mu_t is narrowly continuous and uniformly tight on [a,b].
Nonatomicity at EVERY time implies

    omega_X(delta)=sup_(t in [a,b],x)
                  mu_t([x-delta,x+delta]) ->0 as delta->0.     (AES5)

Indeed a countersequence has t_n converging to t and, by uniform
tightness, bounded centers x_n converging to x. The portmanteau bound
on successively smaller closed intervals would give an atom of mu_t.

For compact eta, the actual even row bounds L_t eta uniformly by a
deterministic constant C_eta. Thus the spatial moduli of both U_eta
and G_eta are bounded by constants times omega_X. The source assertion
is uniform for almost every t and does not require time continuity.

Let g_e be a centered Gaussian density of width e and F_e its CDF.
Smooth the PARTNER POSITION only:

    U_eta,e(t,x)=E[eta(V_t)F_e(x-X_t)],
    G_eta,e(t,x)=E[(L_t eta)(V_t)F_e(x-X_t)].        (AES6)

Splitting the Gaussian displacement at a fixed delta and using AES5
gives uniform convergence U_eta,e->U_eta in (t,x), and uniform
essential-in-time convergence G_eta,e->G_eta in x. Explicitly the
errors are bounded by C_eta[omega_X(delta)+P(|e N|>delta)].

The same conclusion for eta=v uses

    E[|V_t|1_(X_t in I)]
       <=(sup_t E|V_t|^2)^(1/2) mu_t(I)^(1/2),

and G_v=0. Joint continuity of U_eta follows from deterministic-time
L2 continuity of V, continuity of X, and nonatomicity; the displayed
uniform spatial modulus upgrades the usual indicator approximation.
The same proof applies to U_v. Hence the primitives in AES2 are
continuous adapted processes. For compact eta,

    sup_t |P_eta(t)|<=2||eta||_infinity+(b-a)C_eta,  (AES7)

and for eta=v the bound is 2 sup_t E|V_t|.

Define P_eta,e by AES2 with the two functions in AES6. Then

    sup_t |P_eta,e(t)-P_eta(t)| ->0                 (AES8)

with a deterministic bound tending to zero. In particular this is
stronger than convergence sampled along ordinary occupation alone.

## AES3. Exact finite-observation calculus

For fixed e the martingale formula for
eta(V'_t)F_e(x-X'_t), followed by expectation, gives

    partial_t U_eta,e(t,x)
       =G_eta,e(t,x)-E[V'_t eta(V'_t)g_e(x-X'_t)].  (AES9)

This is an absolutely continuous time identity. Its spatial derivative
is E[eta(V'_t)g_e(x-X'_t)]. The actual generator contribution is
EXACTLY G_eta,e; no partner term has been discarded. Evaluating at
the absolutely continuous FIRST position X_t therefore gives

    dP_eta,e(t)
       =E'[(V_t-V'_t)eta(V'_t)g_e(X_t-X'_t)]dt.   (AES10)

Thus P_eta,e is continuous finite variation for each e>0. The standard
semimartingale product rule, with zero cross variation because this
primitive is continuous FV, gives

    V_t P_eta,e(t)-integral_a^t P_eta,e(r)dV_r-P_(v eta),e(t)
       =E'[integral_a^t (V_r-V'_r)^2
                           eta(V'_r)g_e(X_r-X'_r)dr].          (AES11)

All expectations here are over the independent actual partner; X_t
on the first path is unsmoothed. No auxiliary first Gaussian, Markov
restart, source-Palm substitution, or unweighted meeting sum is used.
For eta=1 the required eta=v identity is justified by the displayed
moment and bracket bounds, or by bounded localization followed by
the same integrability estimates.

## AES4. Remove the observation in the stochastic identity

By bounded bracket density and the maximal L2 inequality,

    E sup_t |integral_a^t (P_eta,e-P_eta)dV|^2
        <=4B(b-a) sup_t |P_eta,e-P_eta|^2 ->0.     (AES12)

The endpoint products converge in L2 uniformly in time by AES8 and
E sup |V|^2<infinity. The analogous uniform convergence holds for
P_(v eta), since v eta is still compact smooth; for eta=1 use the
separate v argument in AES2. Consequently the right side of AES11
converges uniformly in probability, in fact in L2 of the time supremum,
to the right side of AES4. This limiting expression is continuous:
the jumps of V P_eta and of integral P_eta dV cancel exactly.

When eta>=0, the right side of AES11 is increasing in t. A uniformly
almost-surely convergent subsequence makes its continuous limit
increasing. Positivity and finite variation of this COMBINATION are
therefore paid before using a crossing representation. No BV conclusion
for P_eta is inferred from the uniform limit of its FV approximants.

## AES5. Identify the limit with actual weighted meetings, then use random intervals

WCP's Gaussian tube theorem applies to the independent pair D=X-X',
W=V-V'. The bounded continuous velocity label eta(V') causes no new
small-gap loss: its absolute value is bounded by ||eta||, and V' has
no jump at a meeting. After a fixed nonzero speed cutoff, ordinary
transverse change of variables gives the label eta(V'_r) at each
meeting. WCP's subquadratic estimate removes the small-speed part.
Its martingale-transform formula gives uniform sixth moments for the
unlabeled total Gaussian tube in the present H6 scope. The same bound
and conditional Fatou control the total weighted meeting mass.

Thus for each deterministic t in (a,b], the right side of AES11
converges in Lp, for 1<=p<6, to AES3. To see the stronger-than-L1
claim explicitly, small-speed removal first gives L1 convergence;
the uniform sixth moment upgrades it by interpolation. There are no
endpoint atoms in the UNCONDITIONAL pair clock at a deterministic t,
because the independent spatial marginals are nonatomic. Conditioning
on the whole first path contracts these Lp norms.

Apply this identification at a countable dense set of t. The
conditional crossing cumulative is the right-continuous cumulative
of a finite signed measure, dominated by the finite positive total
clock. The limit from AES4 is continuous. Equality on the dense set
therefore makes them equal at ALL t, outside one null set of first
paths. In particular the conditional crossing clock has a continuous
version. This proves AES3--4 with their exact label and chronology.

For any first-path stopping time tau and every h with a<=tau<=tau+h<=b,
write

    A_eta^tau(s)=P_eta(tau+s)-P_eta(tau),
    Z_eta(tau,h)=Z_eta(tau+h)-Z_eta(tau).

The same indistinguishable identity gives

    Z_eta(tau,h)
       =V_(tau+h) A_eta^tau(h)
           -integral_tau^(tau+h) A_eta^tau(r-tau)dV_r
           -A_(v eta)^tau(h).                       (AES13)

The stochastic cocycle identity is the ordinary one. No limit has
been interchanged with a compensator conditioned on a future event.
For a finite-rate actual source, its entire path carries only finitely
many retained births almost surely, so the single full-path null set
also excludes all its birth intervals. If expectation convergence
weighted by the number of births is desired, truncate that count;
its finite moments and the WCP total-clock moments remove the tail.

## AES6. A running maximum pays stochastic freezing without BV

For a continuous adapted A=A_eta^tau starting at zero, set

    M_s=sup_(0<=r<=s)|A(r)|,
    H_s=A(s)/M_s if M_s>0, and H_s=0 otherwise,
    Y_s=integral_tau^(tau+s) H_(r-tau)dV_r.

The ratio is predictable and bounded by one. Although A need not
have finite variation, M is continuous, increasing, and adapted.
Associativity of stochastic integration and the product rule for M
give

    integral_tau^(tau+h) A(r-tau)dV_r
       =M_h Y_h-integral_0^h Y_s dM_s,

    |integral A dV|<=2M_h sup_(s<=h)|Y_s|,
    E[sup_(s<=h)|Y_s|^2 | F_tau]<=4B h.            (AES14)

Localization removes any temporary bound on M. In the compact-eta
case its bound is already deterministic. The estimate remains valid
after summing over genuine finite-rate source stopping times by
conditional expectation at each such time. It does not condition the
martingale on a future crossing or on a future denominator.

If a source geometry gives M_h/D_h bounded in probability for a
positive random normalization D_h, AES14 pays the stochastic freezing
error divided by D_h. This is the interface used in the separate
universal positive/critical source-trace corollary. No CIE inverse
clock is needed for this step.

## AES7. Relation to earlier results and surviving limits

For eta=1, U_1=F and U_v(t,X_t)=A(t,R_t), so AES4 is the call-potential
directional semimartingale structure already supplied by ADS. WCP now
identifies its positive clock with actual weighted crossings. The
compact-entropy extension keeps the actual eta-dependent generator
source and each partner velocity label, which are the needed inputs
for a full incoming velocity-measure trace.

The proof does NOT supply a finite unweighted crossing count, BV of
R or P_eta, a later receiving ordinary graph value, or a bound for the
signed nonlinear base current. Those remain separate obligations.

Frozen supporting versions inspected:

- WCP `rank_universal_weighted_crossing_pressure.md`,
  `5bcb52cbbf46275b1e57798ebeffcb5b6f1038ca`.
- PPA `rank_pressure_pair_anchor.md`,
  `edf5e14170a5fa5d78ca7ba857409183757c7848`.
- WSC `root_weighted_source_clock_power.md`,
  `1e1f50c975ebe254878de10bfcd33ff3a9b4744b`.
- ADS `../2026-10-28-continuation/minty_all_order_directional_semimartingale.md`,
  `7b5d1cdd99d7b06af79f1b7cb3ee35c0ca76d17a`.

The original target and fixed window deadline are unchanged.
