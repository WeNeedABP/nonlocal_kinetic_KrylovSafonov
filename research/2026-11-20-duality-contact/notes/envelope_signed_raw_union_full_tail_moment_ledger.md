# SRM35 — Signed raw-union moment dynamics with a logarithmic boundary price

20 November 2026. Author: `/root/envelope`.
**New auxiliary full-tail ledger and explicit long-time scaling;
independent audit requested.** The target remains open.

This note applies the dynamic-moment construction to the LITERAL signed
raw union `W(1-W)/alpha`. Its original source is asymptotically zero
minus the positive birth. No positive native barrier is inserted into
that equation. The negative floor is paid at the true terminal center,
including jump overshoots. On a horizon T, the resulting total birth and
receiving-gap budget is logarithmic in T rather than proportional to T.

Exact inputs read:
- NLR35 v2, `envelope_native_union_label_regularization_v2.md`,
  `b0d6ac553343ed0379f9c8d77413c3eae95a96dc`;
- LPB, `core_log_power_positive_native_barrier.md`,
  `c591ecec4c62239a4c9f26567af3cba1280250a2`, exact copy under
  `../provenance/envelope_sources/research/2026-11-04-window/`;
- RTM35 v4, `root_full_tail_relative_moment_penalty.md`,
  `5969621aa0537aa79c0c861e09593b4d25d8e413`;
- SCR35 v2, `envelope_smooth_compatible_rows_and_hilbert_feedback_law.md`,
  `0c6c2769d3110a56bbf0b83ef4a869b6320e3755`;
- LTL35, `envelope_long_time_raw_dual_scale_ledger.md`,
  `cd7f654c4779b45a28fc65b10acbb07bb4ef9d9e`.

The earlier SRD/LTL raw normal duals already paid a logarithmic negative
tail. The change here is an ACTUAL full-row moment current retaining the
raw union's original birth. Its natural physical scale still grows with T.

## 1. The raw source and the bounded native label

Use the native forward convention

    D=partial_t+v.grad_x,
    (D+L_k)W=h,
    lambda<=k(t,z,w)=k(t,z,-w)<=Lambda,
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.

Put

    R=W(1-W)/alpha,
    B=(1/alpha) integral |Delta_w W|^2 k(t,z,w)nu(dw).    (U1)

The full ORIGINAL identity is

    (D+L_k)R=(1-2W)h/alpha-B.                           (U2)

All receiving velocities occur in B and in L_k R. On each declared
finite classical source compact choose the native stage so that
`epsilon_j=sup |(1-2W)h|/alpha` tends to zero. Then

    (D+L_k)R<=epsilon_j-B.                              (U3)

Choose a fixed smooth plateau map g_0 into [0,1], zero on
`(-infinity,1/4]` and one on `[3/4,infinity)`, and set
`ell=g_0(W)`. Its global bounded first and second derivatives give

    |(D+L_k)ell|<=C|h|+C alpha B,
    Gamma_k(ell)<=C alpha B.                            (U4)

The first estimate is the exact full-tail Taylor remainder. The second
uses `|Delta ell|<=Lip(g_0)|Delta W|`. These estimates do not require
the source to be on an endpoint plateau. At the two native anchor
entrances, R=0 and ell equals the corresponding endpoint i.

The new source is U3. The structural nonzero source of a positive
barrier has NOT been set equal to zero.

## 2. A uniform lower floor on a long native strip

Fix T>=2. Let

    R_v=T^(1/sigma),       R_x=T R_v,
    A_t z=((x-tv)/R_x, v/R_v),        0<=t<=T,
    r_t(z)=(1+|A_t z|^2)^(1/2),
    L_T=1+log T,
    L_gamma(r)=(r^gamma-1)/gamma.                        (U5)

The matrix is transported: `A_t=A_0 exp(-tB)`. The coordinates here
are the native forward coordinates of U2; no reversed-time marginal
is being treated as a new martingale law.

LPB supplies the full original lower bounds for
`R_0=W/alpha` and `R_1=(1-W)/alpha`. Comparing its exact gauge

    rhat=(1+|(x-tv)/(1+t)|^2+|v|^2)^(1/2)

with r_t gives `rhat<=C T^(1+1/sigma)r_t`. Its explicit time gauge
is `(2+t)^(1/sigma)`. Consequently, when
`2alpha L_T<=theta`, its two raw lower bounds may be written

    R_i>=-ell_T,
    ell_T<=C_theta L_T+K_theta L_(2alpha)(r_t).           (U6)

The constants are structural once theta and an exponent ceiling are
fixed. The full classical diagonal is chosen after the required
horizon and exterior radius, as in LPB.

The exact inequalities `-alpha ell_T<=W<=1+alpha ell_T` imply

    R>=-ell_T-alpha ell_T^2.
    R<=1/(4alpha) everywhere.                           (U7)

Write gamma=4alpha. The identity

    alpha L_(2alpha)(r)^2
                 =L_(4alpha)(r)-L_(2alpha)(r)

and the restriction alpha L_T<=theta show that

    R(t,z)>=-C L_T-K L_gamma(r_t(z)),                    (U8)

uniformly when `gamma L_T<=4theta` and gamma is below a fixed
positive exponent ceiling. This is the signed union floor from NLR,
now with the long-time constant displayed. Its entire negative
original tail has growth gamma, not a lost factor 1/alpha.

## 3. A relative cost and its explicit absorption constant

Fix

    0<gamma<=gamma_0<p<min(1,sigma)

and a>0. The restriction p<1 is convenient, not a restriction on the
stable order. Set

    q(t,u)=a[(1+|A_t u|^2)^(p/2)-1].                     (U9)

For any y,z, the Euclidean gauge obeys

    r_t(y)<=2 max(r_t(z),r_t(y-z)).

Therefore U8 implies, with a new structural K,

    R^-(t,y)<=C L_T+
               K L_gamma(r_t(z))+K L_gamma(r_t(y-z)).    (U10)

There is no 1/gamma constant in this splitting:
`L_gamma(2r)=2^gamma L_gamma(r)+L_gamma(2)`,
and `L_gamma(max(r,s))<=L_gamma(r)+L_gamma(s)`.

Define the exact nonnegative absorption constant

    C_(a,gamma)=sup_(r>=1)
           [K L_gamma(r)-(a/4)(r^p-1)]_+.              (U11)

It is finite because gamma<p. If `4K/(ap)>1`, its possible
interior maximizer is

    rho_*=(4K/(ap))^(1/(p-gamma));

otherwise the maximum is at r=1 and C_(a,gamma)=0. In every case

    C_(a,gamma)<=K L_gamma(max(1,rho_*)).                (U12)

If `gamma<=p/2` and
`gamma log_+(4K/(ap))<=theta`, then

    C_(a,gamma)<=C_(p,K,theta)
                           [1+log_+(1/a)].              (U13)

Indeed `rho_*^gamma<=exp(2theta/p)` and
`L_gamma(rho_*)<=rho_*^gamma log rho_*`.
These conditions are enforced by the native alpha limit AFTER a and T
are fixed.

Put

    J(t,z)=C L_T+K L_gamma(r_t(z))+C_(a,gamma).           (U14)

Then the literal raw field obeys the global pointwise bound

    R^-(t,y)<=q(t,y-z)/4+J(t,z).                         (U15)

In particular `R+q>=3q/4-J`: the signed objective remains coercive.
J is a lower-bound payment only. Its derivative and stable source
are not added to U3.

## 4. Signed dynamic moment value and genuine contacts

Take the full separating Hilbert feature family of SCR/RTM, including
the bounded native ell if desired. At a fixed continuous classical
stage define

    V(t,z,H)=inf_mu {
          integral [R(t,y)+q(t,y-z)]dmu(y)
          +(kappa/2)||integral Psi(t,y)dmu-H||^2 }.       (U16)

The infimum ranges over probabilities with finite displayed cost.
Its minimizing feature mean is unique; a full separating family makes
the entire minimizing probability unique. U15 supplies tightness.
On each finite-kappa bounded state region the effective obstacle is
coercive uniformly, so all minimizing supports lie in a compact set.
This yields the same continuous active graph and actual C1 time,
center and target derivatives as in SCR/RTM on legal source
neighborhoods. Nonnegativity of R was not needed for this argument;
U15 replaces it.

Write `b=integral Psi dmu`, `eta=kappa(b-H)`.
The first variation gives

    R(t,y)+q(t,y-z)+<eta,Psi(t,y)> >= c
                with equality mu-almost everywhere.   (U17)

The ORIGINAL receiving gap is

    S(y,w)=R(t,y+(0,w))+q(t,y+(0,w)-z)
                      +<eta,Psi(t,y+(0,w))>-c >=0.      (U18)

Signed R causes no sign loss in this gap: it is the gap above a
genuine minimum of the complete coercive effective obstacle.

The important nonnegative state quantity is `U=V+J(t,z)`. From U15,

    U>=integral R^+ dmu+(3/4)integral q dmu
                              +(kappa/2)||b-H||^2.      (U19)

For later cutoff modifications it is enough to retain coefficient
1/2 instead of 3/4. Thus a U-height stop pays the positive original
raw height, relative p moments, and moment mismatch simultaneously.

On U<=M and a center compact, `|eta|<=sqrt(2kappa M)`.
At a contact, the upper bound on c and U15 give

    q(t,y-z)/2<=C[M+sup||Psi|| sqrt(kappa M)].            (U20)

After adjusting harmless constants this confines every active source
at each fixed kappa, with radius growing like kappa^(1/(2p)).
The original source box is chosen after that radius. There is no
kappa-uniform all-atom compactness claim.

For the point entrance `H_0=Psi(0,z_0)`, q(0)=0 and R(z_0)=0 give

    V_0<=0.                                            (U21)

Unlike the nonnegative RTM value, V_0 need not equal zero. Nevertheless
U19, tightness and the complete moments force the initial optimizing
probability to converge to the point entrance when kappa tends to
infinity at fixed a,T. No finite-kappa Dirac assertion is used.

## 5. Actual full-row dynamics and the signed source inequality

Use the fixed full stable center with baseline lambda_0=lambda/2
and the full target drift

    A_Psi=integral(D+L_k)Psi dmu,
    d_mu(w)=integral Delta_w Psi dmu,
    dH=A_Psi dt+integral d_mu(w)[N-lambda_0 nu dt].       (U22)

The center compensates only its small velocity marks; the bounded
target increments are compensated on ALL marks, exactly as RTM.
The same source and receiving rows are used in U3, U18 and U22.

First retain only a symmetric finite shared annulus A_n in N,
but keep A_Psi and every original row FULL. The unique optimizer
gives the ordinary C1 chain rule between the finitely many shared
jumps. Translating the whole candidate probability leaves both its
relative q cost and its squared feature mismatch unchanged. Therefore
RTM's exact calculation, unaffected by the sign of R, gives

    G_n V=integral(D+L_k)R dmu+P_n
                              -D_res,n-lambda_0 integral_(A_n)G_syn nu,
    P_n=integral L_(k-lambda_0 1_(A_n))q(t,y-z)dmu,
    D_res,n=integral dmu integral S(y,w)
                                  [k(y,w)-lambda_0 1_(A_n)(w)]nu. (U23)

Here `G_syn>=0` is the true translated-candidate gap. Every original
mark outside A_n is still in the positive residual cost, and

    D_res,n>=D_res:=
                  integral dmu integral S(y,w)[k(y,w)-lambda_0]nu.

All full raw R receivers and the original birth remain literal.

For the natural horizon scaling U5,

    |A_t(0,w)|=b_t|w|,
    T^(-1/sigma)<=b_t<=sqrt(2)T^(-1/sigma).

The uniform paired p-power estimate in RTM, after the change of
variables u=b_t w, therefore gives

    |L_k q(t,y-z)|<=C Lambda a/T                       (U24)

for every even bounded row, uniformly in y,z and 0<=t<=T.
This is stronger than using a fixed unscaled matrix constant over
a long horizon. It is an estimate of the actual physical mark
integral, not a rescaling of the original row.

Consequently the finite-activity upper source inequality is

    G_n V<=epsilon_j+C Lambda a/T-Cost_n,
    Cost_n=integral B dmu+D_res
                          +lambda_0 integral_(A_n)G_syn nu.    (U25)

The actual smooth approximately compatible-row construction of
SCR supplies the finite-annulus Hilbert feedback law, with its
declared small source errors. A nonnegative continuous birth
certificate is used before weak passage, as in RTM v4; the original
birth is restored by the explicit comparison/tail procedure below.
The signed coercivity U15 is enough for unique-optimizer continuity
and compact feature-tail existence. It replaces the nonnegative-field
coercivity used in SCR.

## 6. True terminal floor, stopping, and infinite shared activity

For any honest bounded stop tau<=T on a legal source experiment,
the finite-annulus inequality gives

    E V_tau+E integral_0^tau Cost_n dt
                       <=E V_0+epsilon_j T+C Lambda a. (U26)

One must not drop the signed terminal value. Instead add its actual
center floor and use U19:

    E U_tau+E integral_0^tau Cost_n dt
       <=E V_0+epsilon_j T+C Lambda a+E J(tau,Z_tau).    (U27)

In particular a jump exit uses the TRUE post-jump center and optimum.

The full baseline, and uniformly all its finite symmetric annular
approximations, satisfy the standard explicit tail estimate

    P(sup_(s<=T)|V_s-V_0|>A)
                              <=min(1,C T A^(-sigma)). (U28)

For completeness, count marks larger than A/2 and use the L2 maximal
bound for the compensated remaining marks. Their quadratic variation
is at most C T A^(2-sigma), and the row is even, so no unrecorded
truncation drift occurs. The same proof applies to every annular
approximation.

For initial anchors in a fixed compact, the exact flight identity
gives

    sup_(t<=T) r_t(Z_t)
        <=C[1+T^(-1/sigma) sup_(s<=T)|V_s-V_0|].        (U29)

Indeed `X_t-tV_t=X_0+integral_0^t(V_s-V_t)ds`.
Thus the supremum gauge has a uniform sigma-power tail. If
gamma<=gamma_0<sigma, integration of that tail yields

    E sup_(t<=T)L_gamma(r_t(Z_t))<=C_(gamma_0,sigma).    (U30)

This bound is uniform as gamma decreases to zero. It can be proved
directly from `L_gamma(r)=integral_1^r u^(gamma-1)du`.
Choosing one exponent beta strictly between gamma_0 and sigma
also gives uniform integrability of the terminal floors.

The actual feedback laws therefore pass to a full shared stable
law as in SCR/RTM. For terminal values, apply lower Fatou to the
NONNEGATIVE U, and use the uniform integrability just proved for J.
For costs retain a fixed finite annulus, pass its nonnegative
receiving integrals, then exhaust all marks monotonically. The
birth certificate is continuous or lower semicontinuous in this
construction. Honest stops are passed through buffered regular
levels; no boundary equation is used after a source exit.

The resulting full estimate is

    E U_tau+E integral_0^tau [
          integral B dmu+D_res+lambda_0 integral G_syn nu]dt
            <=Q_T,

    Q_T=E V_0+epsilon_j T+C Lambda a+E sup_(t<=T)J(t,Z_t)
       <=C[L_T+1+log_+(1/a)+a]+epsilon_j T              (U31)

for point entrances, under the exponent restrictions in U13.
A small compatible-row source error adds its actual error times T.

The same bound yields

    P(sup_(live t<=T)U_t>M)<=Q_T/M.                      (U32)

To prove it, stop at the first U crossing and use U>=0 elsewhere in
U27. J is used only as the terminal lower bound, so there is no
unrecorded D J or L J source. True overshoots are included in U32.

This distinction is essential: U is not claimed to satisfy U25
with the same source. Its stopped estimate follows from the signed
V equation and the explicit maximal center floor.

## 7. Birth, label purity and complete physical moments

From U4, the SAME full label target obeys

    E total_variation(H^ell drift)
                           <=C||h|| T+C alpha Q_T,
    E sup|H^ell martingale|^2<=C alpha Q_T.              (U33)

Compatible-row and exterior errors enter with their actual additional
drift/energy budgets. There is no kappa alpha or kappa source term:
the dynamic moment source cancels before U3 is used.

Starting from H^ell=i, U19 and U32 imply

    sup_(live t)|integral ell dmu-i| ->0
                       as alpha,||h|| ->0 and kappa ->infinity, (U34)

in the declared fixed-a,T order. The original classical index and
legal source box are chosen after the finite-kappa contact radius;
then alpha decreases; a countable diagonal may be used only with
the stated uniform bounds.

The retained synchronous gap pays the actual moment reselection,

    E sum ||Delta(b-H)||^2<=2Q_T/kappa.                 (U35)

The relative p-moment bound follows from U19 and is uniform in kappa.
Under RTM's explicit complete-moment, target-path and row-occupation
identifications, the genuine physical contact probability therefore
has the full stochastic current

    d<mu,psi>=<mu,(D+L_k)psi>dt
                +integral <mu_-,Delta_w psi>[N-lambda_0 nu dt], (U36)

with residual row k-lambda_0>=lambda/2 on EVERY mark. The complete
current is conditional on that actual limit; a finite collection
of moment equations is not substituted for U36.

The signed raw construction strengthens the budget available on
that genuine current. It does not turn a mean into a genuine point
or furnish a common density for the two colours.

## 8. Native Borel exteriors: a whole-obstacle minorant and explicit errors

This section explains how to keep original receiving values when
the finite-stage exterior is only Borel. Work first on a fixed
center compact and U-height stop M, with fixed a,T,kappa,alpha.
Set `eta_* = sqrt(2kappa M)` and let P bound ||Psi||.

Choose a smooth source cutoff chi equal to one on all legal contacts
and a buffer, with its transition still in the classical box.
Use a cutoff in the scaled absolute gauge r_t(y), with chi=1 on
r_t<=L and chi=0 on r_t>=2L. Let

    R_low(t,y)=-C L_T-K L_gamma(r_t(y)),
    Rhat=chi R+(1-chi)[R_low-2eta_* P-1].              (U37)

Keep every globally smooth physical test unchanged. Replace only the
possibly Borel native feature by a bounded continuous extension
through the same cutoff; in vector notation write Psihat, with

    delta R=R-Rhat>=0,
    delta Psi=Psi-Psihat,
    delta R>=eta_* ||delta Psi||.                     (U38)

The last inequality follows by taking P large enough for the bounded
feature difference. Hence on the height stop, for every actual eta,

    Rhat+<eta,Psihat><=R+<eta,Psi>.                     (U39)

The original effective-obstacle receiving gap is consequently
nonnegative, not merely a signed truncation error.

The added negative margin in Rhat does not destroy coercivity.
The quarter-q reserve in U15 absorbs it whenever r_t(z)<=L/4,
provided L is sufficiently large. In general it is enough to use

    Jhat(t,z)=J(t,z)+(2eta_*P+1) zeta(r_t(z)/L),          (U40)

where zeta is a smooth function between zero and one, zero on
[0,1/8] and one on [1/4,infinity). Then

    Rhat^-(t,y)<=q(t,y-z)/2+Jhat(t,z).

For r_t(z)<=L/4, every modified receiver has relative gauge at least
a fixed multiple of L, so q/4 absorbs the added margin. For larger
center gauge, the extra term in Jhat pays it. U28--U30 give

    E sup(Jhat-J)<=C(2eta_*P+1)L^(-sigma).               (U41)

Thus even the TRUE far jump overshoot has a vanishing boundary
price when L is chosen after the finite parameters. A global
constant eta_* is not silently added to the terminal budget.

On the live center compact Jhat=J once L is large. The U20 contact
bound, together with the q/4 margin absorption, then excludes all
new exterior active points. Rhat=R and Psihat=Psi at every source
used by the ledger.

Here is the exact full-receiver bookkeeping for the cutoff law.
Let `Ghat_syn` be its actual translated-candidate gap and let
`S_orig` be U18 formed with the ORIGINAL R,Psi and the same
source level c. By U39, S_orig>=0. Define

    G_R,orig(w)=Ghat_syn(w)+integral delta R(t,y+(0,w))dmu(y)>=0.

Reconstructing U23 before estimating any tail gives

    G_ext Vhat
      =integral(D+L_k)R dmu+P_rel
        -integral dmu integral S_orig(k-lambda_0)nu
        -lambda_0 integral G_R,orig nu
        +<eta,integral dmu integral
                          delta Psi(t,y+(0,w))(k-lambda_0)nu>.  (U42)

The source and receiving R values in U42 are ORIGINAL. The last
feature-tail term is real and has not been set to zero. Its absolute
value is bounded by the finite eta_* times the actual tail error.
The receiving label in the cutoff target is Psihat; it becomes
the original one only after that tail error tends to zero. All
globally smooth physical test coordinates were unchanged throughout.

The needed tail errors tend to zero in the legal order. On the
live source compact, changed receivers have |w| at least a fixed
multiple of L T^(1/sigma). By U7--U8 and U37, their R error is bounded
by a constant times

    alpha^(-1)+L_T+L_gamma(r_t(receiver))+eta_* P.

Integrating over the physical stable tail and multiplying by T
bounds the total error by

    C[alpha^(-1)+L_T+eta_*P+L_gamma(L)] L^(-sigma)
                              +C L^(gamma-sigma).      (U43)

The uniform tail identity used here is

    integral_L^infinity L_gamma(r) r^(-1-sigma)dr
      =L_gamma(L)L^(-sigma)/sigma
                           +L^(gamma-sigma)/[sigma(sigma-gamma)].

Label value/energy tails are bounded by C L^(-sigma), and their
multiplier error by C eta_*P L^(-sigma), in the same time-integrated
scaled convention. The original squared-W birth tail has the same
U43 bound: `|W|<=1+alpha ell_T`, and the algebra used in U7--U8
bounds `alpha ell_T^2` by C[L_T+L_gamma].

For the smooth compatible-row construction, first retain a continuous
fixed-lower-row birth over the classical bounded receiving region.
The original row makes its source/label certificate nonempty.
SCR's partition of unity preserves those certificates up to an
arbitrarily small delta. Ellipticity compares that continuous birth
to the original full B up to U43, with a structural positive coefficient.
Restoring R's full source and U42 adds the actual U43 and feature-tail
errors. This proves a full ORIGINAL receiving ledger with perhaps
a structural coefficient in front of B; U33 only changes by the
corresponding structural constant.

Choose L after the finite parameters so that U41--U43 and the
feature errors are as small as required, and then choose the
native classical source box beyond the entire transition region.
This is consistent with LPB's prescribed exterior diagonal. No
original exterior value is declared zero, and no weak continuity
of a Borel receiving field is assumed.

## 9. The precise long-time improvement and the remaining scale loss

After the fixed-T native and classical limits, U31 gives

    total original birth + full residual receiving work
          + shared reselection work <= C[1+log T+log_+(1/a)+a]. (U44)

The average per unit ORIGINAL physical time is therefore at most
that quantity divided by T. With fixed a it tends to zero.

This is a real improvement over inserting a positive native barrier
with a structural source throughout a length-T strip. It is paid by
the logarithmic negative terminal floor of the literal raw union.

The geometric price is still explicit. U19 yields

    E integral |A_t(y-Z_t)|^p dmu
                                <=C[1+Q_T/a].          (U45)

Thus the physical velocity and spatial scales include respectively
T^(1/sigma) and T^(1+1/sigma). Fixed a permits an additional logarithmic
moment factor. Choosing a of order L_T makes the scaled p-moment
bound uniform, while both Q_T and the total q-price remain O(L_T).
Neither choice gives fixed-physical-scale contact fidelity.

The next task is to use the ACTUAL full receiving work in U44 on
short original-time windows, or to prove a source-sensitive
communication estimate on the naturally growing relative scale.
Average-small source alone, after forgetting its carrier and scale,
does not exclude the two colours. No unrestricted Holder exponent
or target counterexample is claimed.
