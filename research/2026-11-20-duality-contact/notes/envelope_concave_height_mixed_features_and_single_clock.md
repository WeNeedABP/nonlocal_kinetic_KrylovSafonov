# HCL35 — One concave-height clock pays all mixed physical–height features

20 November 2026. Author: `/root/envelope`.
**Finite-stage source theorem, inverse-clock compactness lemma, and receiving-height tightness.**
The unrestricted target remains open. This note does not identify a physical-time augmented martingale problem or remove a possible vertical defect.

Inputs and interfaces: the exact dynamic-feature cancellation in RTM35 v4 (`5969621aa0537aa79c0c861e09593b4d25d8e413`), actual feedback scope in SCR35 v2 (`0c6c2769d3110a56bbf0b83ef4a869b6320e3755`), and the compact inverse-embedding argument in FMC35 v2 (`1d723af2330db2f5f3102094df25ec09816c494b`). Every claim below involving an actual experiment assumes that experiment and its original receiving rows have already been constructed within those scopes. The elementary source identities themselves require no optimizer.

## H1. Exact concave-height source and its jump square

Let `F>=0` be a finite-stage classical field, with its actual globally defined receiving values, and let

    P=partial_t+v.grad_x+L_k,    lambda<=k<=Lambda,
    P F<=A,                    A>=0.                         (H1)

The row is increment-even. The full stable mark measure is `nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`. The classical source and full-tail integrability needed for the displayed formulas are assumed at each source. Define, for `R>=1`,

    phi_R(h)=R h/(R+h),   c_R=phi_R(F),
    B_F=A-PF>=0,
    D_R=integral R^2(F_receiver-F)^2
                  /[(R+F)^2(R+F_receiver)] k nu.           (H2)

The concave chain rule is EXACT:

    P c_R=phi_R'(F) PF-D_R,
    S_R:=A-P c_R
        =A(1-phi_R'(F))+phi_R'(F)B_F+D_R>=0.              (H3)

Indeed, for `h,h'>=0`,

    phi_R(h)+phi_R'(h)(h'-h)-phi_R(h')
        =R^2(h'-h)^2/[(R+h)^2(R+h')].                    (H4)

There is no replacement of a receiving height by a source height. Also

    (phi_R(h')-phi_R(h))^2
       =[R^2/(R+h')]
          * R^2(h'-h)^2/[(R+h)^2(R+h')],

so the ORIGINAL full jump square satisfies

    Gamma_k c_R<=R D_R<=R S_R.                           (H5)

In particular the right side pays every far receiving value as well as the singular small-mark part.

## H2. A single resolvent controls all the others

For `R>=1`, pointwise in source and receiver heights,

    phi_R'(h)<=R^2 phi_1'(h),
    D_R(h,h')<=R^2 D_1(h,h'),
    1-phi_R'(h)<=1-phi_1'(h).

Consequently

    S_R<=R^2 S_1,       Gamma_k c_R<=R^3 S_1.             (H6)

For `1<=R<=2` there is also the useful two-sided comparison

    S_1/4<=S_R<=4S_1.                                   (H7)

For the lower bound, `phi_R'>=phi_1'`, `D_R>=D_1/R`, and
`1-phi_R'>=(1-phi_1')/R^2`; substitute in H3. All terms in that formula are nonnegative, so no uncontrolled signed cancellation is used.

The fixed interval `[1,2]` already separates ALL height distributions, including the compactified point `h=infinity`. More precisely, the uniform closed linear span of `1` and `phi_R`, with rational `R` in `[1,2]`, is `C([0,infinity])`. Here `[0,infinity]` is the one-point compactification. For distinct `R,S`,

    phi_R phi_S=RS/(R-S) * (phi_R-phi_S).                (H8)

Repeated factors follow by uniform limits because `|partial_R phi_R|<=1`. Thus the closed span is an algebra. The function `phi_1=h/(1+h)` is a homeomorphism onto `[0,1]`; polynomials in it approximate every continuous function there. This proves the density assertion. No expansion at unbounded height is used.

## H3. Exact mixed-feature estimates

Let `psi(t,x,v)` be a bounded smooth physical test for which, on the relevant strip and for every row in the declared ellipticity interval,

    ||psi||_infinity<=K_psi,
    |P psi|<=L_psi,        Gamma_k psi<=E_psi.            (H9)

Compact smooth physical tests, or transported compact tests on a fixed strip, have these bounds. The exact product identity is

    P(psi c_R)=psi P c_R+c_R P psi
                  +integral Delta_w psi Delta_w c_R k nu. (H10)

Using `P c_R=A-S_R`, `0<=c_R<=R`, and H5 gives

    |P(psi c_R)|
       <=K_psi A+R L_psi+(E_psi/2)
                         +(K_psi+R/2) S_R
       <=C_(psi,R)(1+S_1).                              (H11)

The displayed cross estimate is `sqrt(E_psi R S_R)<=E_psi/2+(R/2)S_R`. Likewise,

    Gamma_k(psi c_R)
       <=2K_psi^2 R S_R+2R^2 E_psi
       <=2K_psi^2 R^3 S_1+2R^2 E_psi.                  (H12)

For `R` in `[1,2]`, these constants are uniform in `R`. For arbitrary fixed `R>=1`, their polynomial growth is explicit. The estimates include the ORIGINAL full operator and actual receiving height. They do not assume a uniform native derivative bound for `F`.

Choose a countable dense family of physical compact smooth tests, together with the constant `1`, and the mixed features `psi_m phi_R` for rational `R` in `[1,2]`. They separate probability measures on phase times compactified height. One may also include all integer `R>=1` for the receiving-tail estimate in H7 below. Choose fixed positive Hilbert weights so that the squared weighted sup norms, the constants in H11--H12, and their squares have summable tails. Such weights can be chosen from the physical test constants and `R` alone. They need not depend on the native stage.

At each individual classical stage the composed feature derivatives may be large. This affects finite-stage regularity constants; it does not alter H11--H12. For `R>=1`, the derivatives of `phi_R` with respect to height satisfy `|phi_R'|<=1`, `|phi_R''|<=2`, so the same chosen Hilbert tails remain valid at that fixed stage, multiplied by its finite local derivative constants for `F`.

## H4. Dynamic target budget, including the true exit

Suppose an actual dynamic-feature experiment has genuine active probabilities `mu_t`, its same common baseline Poisson noise of intensity `lambda_0 nu dt`, and a target coordinate for `c_R` satisfying

    d H_R=E_(mu_t) P c_R dt
       +integral d_R(t,w) (N-lambda_0 nu dt),
    d_R(t,w)=E_(mu_(t-)) Delta_w c_R.                  (H13)

For full stable marks the target increment is bounded and square integrable; the compensation convention is the same as RTM/FMC. Assume its value `V>=0` contains the penalty

    (kappa a_R^2/2)|E_mu c_R-H_R|^2,

where `a_R>0` is the fixed coordinate weight. Let `tau<=T` be an honest stopping time, including its actual jump exit. Assume the usual value bound `E V_theta<=Q` for its localizing stopping times `theta<=tau`, as supplied by the actual RTM source ledger. Localization first and the square estimate below justify optional expectations. Since `E_mu c_R>=0` also at the TRUE endpoint,

    E H_R(tau)>=-sqrt(2Q)/(a_R sqrt(kappa)).

Therefore

    E integral_0^tau E_mu S_R dt
       <=E H_R(0)+A T+sqrt(2Q)/(a_R sqrt(kappa)).       (H14)

For the point entrance `H_R(0)=phi_R(F_0)`, this is at most

    E F_0+A T+sqrt(2Q)/(a_R sqrt(kappa)).               (H15)

The special coordinate `R=1` has the still smaller initial bound `H_1(0)<=1`. By Jensen and `lambda_0<=k`, the actual martingale bracket obeys

    E <M_R>_tau
       <=R E integral_0^tau E_mu D_R dt
       <=R E integral_0^tau E_mu S_R dt.              (H16)

The proof does not assume a nonnegative target path. Its approximate lower bound comes from the actual value penalty at the true terminal state. A time integral of the ORIGINAL negative source is being paid; it is not deleted.

For finite-stage localization, use the stopped coefficient bounds first. H14 and H16 then permit passage by Fatou and the usual square-integrable localization. The conclusions require the actual terminal value bound and the literal original-source target equation H13; a reselected target without that equation is insufficient.

## H5. One clock gives actual Hilbert Aldous control

Put

    s_t=E_(mu_t) S_1,
    C(t)=t+integral_0^t s_r dr.                        (H17)

H14 gives a uniform expectation bound for `C(tau)`. At each finite stage, on its live interval, `C` is continuous and strictly increasing. Let `T(u)` be its right-continuous inverse, with the stopped process frozen after its actual endpoint. Then `T` is nondecreasing and `1`-Lipschitz.

For every mixed feature `psi phi_R`, H11--H12 and Jensen imply that its target drift and bracket are bounded in absolute value by

    C_(psi,R)(1+s_t) dt.                              (H18)

After the inverse time change, both have densities bounded by `C_(psi,R)` with respect to `du`. Thus for inverse-filtration stopping times `theta` and bounded clock horizons,

    E|H_j(T(theta+delta))-H_j(T(theta))|^2
                                      <=C_j(delta+delta^2). (H19)

With the fixed summable Hilbert weights from H3, the same estimates control coordinate tails. They give genuine Hilbert-valued compact containment and Aldous tightness in the NEW clock. Physical compact smooth feature coordinates have their stronger bounds with respect to physical `dt`; their drift and bracket acquire the factor `T'(u)` after the change of time.

This statement is deliberately different from physical-time Aldous. Total `L1` drift and bracket bounds alone do not give physical-time Aldous; dissipation may concentrate into short physical intervals.

## H6. What compact inverse embeddings do and do not give

Assume, in addition, the actual experiment has on its chosen height/center stop a uniform bound for

    E_mu F + E_mu q(a-Z)<=M,

where `q` controls a positive relative physical moment, and its feature penalty forces the chosen complete mixed moments to agree with the targets as `kappa` tends to infinity. Define the actual augmented active measure

    muhat_t(da,dh)=mu_t(da) delta_(F(t,a))(dh).          (H20)

On a bounded center set, these measures lie in a compact subset of probability measures on phase times `[0,infinity]`. The height first moment prevents mass at `h=infinity`, including under weak limits. The mixed-feature embedding is continuous and injective on this compact set, so its inverse is uniformly continuous. H19 and the vanishing moment mismatch therefore give tight augmented active-measure paths in the inverse clock, by exactly the compact inverse argument used in FMC. Actual jump exits remain separate terminal states; localization errors must be removed using their genuine probability bounds.

A limiting physical-time coordinate `T(u)` can have FLAT intervals. Physical smooth moments have zero drift and bracket on these intervals, so the physical marginal is frozen there. Mixed height moments can retain finite drift or quadratic variation on them. A vertical height martingale or dissipative defect is therefore not ruled out. Its identification, sign, and interaction with original receiving heights require additional work. In particular H19--H20 alone do not identify every mixed martingale with the original common Poisson noise and do not authorize a physical-time augmented current without a defect term.

The new clock can also have arbitrarily small physical speed. A kinetic estimate in the new clock cannot be asserted with a uniform physical transport/noise coefficient merely from H19.

## H7. Genuine receiving heights are tight on finite mark annuli

The exact defect supplies an explicit tightness estimate on the ORIGINAL receiving carrier. For `0<=h<=M`, `h'>=L>=max(2M,1)`,

    D_1(h,h')>=(h')/[8(1+M)^2].                       (H21)

Consequently H14 implies

    E integral_0^tau integral mu_t(da)
        integral 1_(F(source)<=M, F(receiver)>=L) k nu dt
       <=8(1+M)^2 Q_1/L,                              (H22)

where `Q_1` is the right side of H14 for `R=1`. The mark integral here is the full one, not merely an annulus.

If the source occupation also has `E integral E_mu F dt<=Q_F`, then on any fixed finite mark annulus `A={r<|w|<R_0}`, its high-source part has mass at most `Lambda nu(A) Q_F/M`. Thus H22 already gives receiving-height tightness by first choosing `M` and then `L`.

There is a sharper weak-`L1` form when the integer-height targets are included. Take integer `R` with `L/4<=R<=L/2`, and restrict to source `h<=R`, receiver `h'>=L`. Then

    D_R(h,h')>=h'/24.                                (H23)

After taking the moment-penalty limit at each fixed `R`, H15 is bounded by `Q_0=E F_0+A T`, independently of `R`. Hence

    limsup_n E integral_0^tau integral mu_(n,t)(da)
        integral_A 1_(F_n(receiver)>=L) k_n nu dt
       <=C[Q_0+Lambda nu(A) Q_F]/L.                  (H24)

The order is explicit: choose `L` and its fixed coordinate `R`, then let the native/moment sequence make `a_R sqrt(kappa_n)` large; only afterward send `L` to infinity. At finite parameters, retain the error in H14. Every high original receiver is still present.

Neither H22 nor H24 implies uniform integrability of receiving FIRST moments. A receiving mass `1/L` at height `L` has bounded defect for every fixed resolvent and can carry a nonvanishing first-moment tail. Nor do these estimates force the jump-square contribution of physical marks `|w|<r` to vanish uniformly as `r` tends to zero. The possible vertical defect in H6 is therefore a real remaining identification question.

## H8. Supported progress and next action

One exact, source-paid clock controls a complete separating physical–height family with fixed native-independent weights. It gives a concrete inverse-clock compactness mechanism and tight ORIGINAL receiving heights on each finite mark annulus. These statements strengthen a bare total drift estimate while preserving physical-time losses and true exit values.

The next action is to identify the clock-limit mixed drift and martingale measures, including the vertical terms on flat physical-time intervals, and determine whether the concavity reserves make those terms favorable for a native height/label comparison. A claim that the vertical defect vanishes, that the two colors share a physical carrier, or that this proves the target would go beyond this note.
