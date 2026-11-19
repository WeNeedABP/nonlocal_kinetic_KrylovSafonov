# One-sided posterior repair and the exact outer-row source debit

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **QRP32**, version 1.
Status: exact frozen-current selector, source-cost reduction, and
conditional own-law cutoff ledger. Independent audit requested.
The native signed-history estimate remains open.

Use PSD32 at `8599bc4a6f86d340695f19c5cda88bb15166295b`, with its
actual prior, actual conditional live mean, full-mark integrability
premise and definitions

    a=delta_w^2 U,
    c=delta_w^2(K*u^2)-2 fbar delta_w^2(K*u),
    J(q)=(1/2)int q c dmu dnu,
    q_lo=lambda/2, q_hi=Lambda+lambda/2, r=Lambda/2.

The letter c here denotes a loss curvature, not velocity. The complete
live-field term is still NBC7; an original PDE tangent is never
replaced by the chosen row's tangent.

## 1. A nonnegative coefficient current needs only one conflict set

Set the extremal source row q_*=q_hi on a<0 and q_*=q_lo on a>=0.
Its value on a=0 has no source effect. Define

    q_rep=q_hi on {a<0,c>=0},
    q_rep=q_lo elsewhere.                                      (QRP1)

One may also set q_rep=q_hi on {a=0,c>0}, at no source cost.
This is common at a physical state and never receives an immutable
tag argument. Since the difference q_rep-q_lo is supported where
c>=0, its EXACT coefficient current satisfies

    J(q_rep)=q_lo D_0+r int_(a<0,c>=0)c >=q_lo D_0>=0,
    D_0=(1/2)int c dmu dnu
       =int P(y)|u(y+(0,w))-u(y)|^2dy nu(dw).                    (QRP2)

The exact extra source over q_* is only

    E_rep=r int a_- 1_{c<0} dmu dnu.                           (QRP3)

Positive curvature is never purchased. Negative curvature aligned
with positive posterior loss curvature retains the source-extremal
high row and helps the current. Thus (QRP3), rather than int|a| or
a coefficient-only energy, is the precise source payment required
by this particular full-current repair.

This does not prove that the repair is source admissible. It also
does not construct its posterior-feedback law. PSD32's per-state
or averaged source constraints and actual-law requirement remain.
The same row must be used at all ages of a rectangle. To obtain
one row from (QRP1), replace c by the DECLARED nonnegative weighted
age integral of c, when finite. Then (QRP2)--(QRP3) concern that
age-integrated objective only. Separate repairs at each age would
silently change the physical law.

## 2. The exact raw-fold algebra on the conflict set

Suppose locally the source potential is the raw fold H(F)=min(F,1-F)
of one classical original field. At a sender choose its supporting
slope s in {+1,-1}; put

    D=delta_w^2 F,
    R_w=sD-delta_w^2 H(F)>=0.                                 (QRP4)

For the prescribed ORIGINAL comparison row k in [lambda,Lambda],
the full paired drift integrand, apart from its original source, is

    (q-k)sD-qR_w=(q-k)a-kR_w.                                (QRP5)

This includes both actual opposite receivers. On the repair conflict
set a<0,c<0, the selected row is q_lo and (QRP5) equals

    (k-q_lo)a_- -k R_w.                                      (QRP6)

Thus a large fold-crossing remainder helps: whenever

    R_w >= (1-q_lo/k)a_-,

the entire paired contribution in (QRP6) is nonpositive. One need
not charge a_-, and R_w separately as adverse terms. The difficult
part can already occur with R_w=0, namely negative paired curvature
within one small-height branch. In particular c<0 by itself does
not create an additional fold-crossing reserve.

For a nonnegative source potential U, independently of the fold
representation, every mark obeys

    a_-<=2U(z).                                               (QRP7)

If the raw fold is allowed to be negative at far original receivers,
(QRP7) must instead include their negative parts. A nonnegative
UGL barrier potential permits (QRP7) as written. No unpriced
original overshoot is being discarded.

## 3. A genuine frozen same-branch conflict, with its exact scope

The sign c<0 does not force the native field to cross its fold.
Here is a direct illustration, independent of a special selector.
Use a standard Gaussian phase observer in dimension d=1. The two
source states are z_0=(0,0) and z_1=(1,A), with A>0 fixed, and masses
pi and 1-pi. On their distinct spatial slices set

    F(0,v)=epsilon phi(v), phi(0)=1, 0<=phi<=1,
    F(1,v)=1-epsilon,

where phi is smooth, equals less than one on a fixed velocity
annulus, and epsilon<1/4. A smooth interpolation in position makes
one bounded field; it is not declared to solve the original PDE
on a positive-time strip. Its sending values are epsilon and
1-epsilon. With b=(1,A), theta=pi/(1-pi), the class-1 posterior is

    p_pi(y)=[1+theta exp(-b.y+|b|^2/2)]^(-1),
    u(y)=epsilon+(1-2epsilon)p_pi(y).

At source zero, the supporting squared loss equals
(1-2epsilon)^2 B_pi(v), where

    B_pi(v)=E[(1+theta exp(-b.G-A v+|b|^2/2))^(-2)]

and G is standard Gaussian in phase. For every fixed w!=0,

    lim_(pi downarrow0) delta_w^2 B_pi(0)/theta
       =-4 exp(|b|^2)[cosh(Aw)-1]<0.                           (QRP8)

Indeed (B_pi(v)-1)/theta tends to
-2 exp(|b|^2-A v) by dominated convergence, using
0<=[1-(1+x)^(-2)]/x<=2 and the finite Gaussian exponential moment.
The same argument is uniform on a compact v interval. Choose pi
small and then FIX it, so c(z_0,w)<0 on a fixed compact annulus.
At those same marks

    a(z_0,w)=epsilon[phi(w)+phi(-w)-2]<0,
    R_w=0.                                                     (QRP9)

The conflict debit there has order epsilon, while the actual live
jump square has order epsilon^2. The original absolute paired
curvature has order epsilon and has not disappeared. This rules
out paying the conflict by a uniform multiple of just the fold
crossing or live bracket at one snapshot. It does NOT rule out its
full time payment, a source allowance proportional to epsilon, or
an additional reserve in the complete native problem. No target
counterexample is claimed.

## 4. A constant outer row: its own-law Gronwall cost

There is a related law-independent cutoff modification. Set

    q_rho=q_* for |w|<=rho,
    q_rho=q_lo for |w|>rho.                                    (QRP10)

The source excess is exactly r int_(|w|>rho)a_- nu. If U>=0,

    e_rho(z)<=beta_rho U(z),
    beta_rho=2r nu(|w|>rho)
       =Lambda |S^(d-1)| rho^(-sigma)/sigma.                    (QRP11)

Suppose the extremal source certificate on the actual valid region
is TU+L_(q_*)U<=A-Res with Res>=0. Then the NEW row satisfies

    TU+L_(q_rho)U<=A-Res+beta_rho U.                            (QRP12)

Whenever an actual q_rho law and the honest stopped source formula
are available, the exact discounted ledger is

    E[e^(-beta_rho(t wedge tau))U_(t wedge tau)]
       +E int_0^(t wedge tau)e^(-beta_rho s)Res_s ds
       <=E U_0+A E int_0^(t wedge tau)e^(-beta_rho s)ds.         (QRP13)

It retains the true exit postvalue. Thus, for deterministic t<=T,
the available undiscounted bound costs e^(beta_rho T), not merely
beta_rho. In particular an OLD-law estimate EU=O(alpha) cannot be
inserted into (QRP11) to claim an additive O(alpha rho^(-sigma))
source on this new law. Such a transfer would be circular.

For a fixed smooth UGL selector in place of the ideal q_*, changing
only |w|>rho is a bounded finite-rate row perturbation. One can
construct the new law by the ordinary finite-mark likelihood or
interlacing construction, retaining its original selector error in
A. The density ratios stay in a fixed positive compact interval;
their action is O(T rho^(-sigma)). The stopped unbounded-source
passage requires the same UGL subcritical exit uniform integrability.
This paragraph does not construct the discontinuous posterior row
in (QRP1), nor infer a quantitative bound uniform in rho.

This cutoff principle is closely related to the older CCA source
ledger, which removes the outer tail entirely and charges precisely
a beta U term. Its actual discounted source and the warning about
weak, rather than common-occupation, proximity are already proved
there. The full constant outer row in (QRP10) is different, but
the zeroth-order source cost is not a new principle.

## 5. Quantitative path proximity is still weaker than native decoding

For any actual common row q_rho in [q_lo,q_hi] that equals q_lo on
|w|>rho, thin its marked jumps into a q_lo stable baseline and the
remaining small-core intensity (q_rho-q_lo)nu. The baseline has
deterministic compensator and hence is a stable Levy process in
the enlarged filtration; independence from the excess is not
needed. Under the symmetric convention,

    V_t=V_0+L_t+M_t,
    E sup_(t<=T)|M_t|^2<=C T rho^(2-sigma),
    E sup_(t<=T)|X_t-X_0-tV_0-int_0^t L_s ds|^2
                                         <=C T^3 rho^(2-sigma). (QRP14)

The excess is a square-integrable compensated small-jump martingale;
its bracket is bounded by C T rho^(2-sigma). Evenness makes its
compensation drift zero. All large baseline jumps are retained.
This proves a useful coupling proximity to the constant kinetic
stable law without any derivative of the rough core coefficient.
It does not prove total variation proximity, an unsmoothed common
component, or a rate for decoding an alpha-Hölder native field at
an exponentially small scale. Those distinctions are essential.

The concrete new target is the time-integrated CONFLICT debit
(QRP3), or its surviving same-branch part in (QRP6), on one actual
posterior-selected native law. Proving only (QRP14) would leave
that source/current and fine-face problem unresolved.

## Sources and provenance

- PSD32 and NBC32, the exact source/current formulas cited above.
- CCA, `../../2026-11-08-endpoint-communication/notes/common_core_actual_law_annular_receiver_budget.md`,
  `63e2d4351ff4dfb4124679ea362681a162dcccb6`, complete source read:
  nonnegative outer-receiver deletion, beta U, actual discounted
  source, arbitrary-core proximity and common-occupation gate.
- CFC, `../../2026-11-09-signed-current/notes/common_folded_finite_core_native_ledger.md`,
  `966b16f01d30b931d803960e5880c3ec7f4e21b1`, complete source read:
  raw-fold identity, genuine receiving remainder and actual live
  ledger on a different, INNER-constant row.
- CSO, `../../2026-11-13-continuation/notes/constant_small_core_actual_source_overlap.md`,
  `6d653297601126b74f5c3eb93ad2d7b98fe6ef7c`, complete source read:
  actual no-proposal overlap for an inner-constant row with an
  explicit cutoff cost. It does not apply to (QRP10)'s variable core.

Fixed deadline: 2026-11-19 13:15:45 UTC. The target remains unresolved.
