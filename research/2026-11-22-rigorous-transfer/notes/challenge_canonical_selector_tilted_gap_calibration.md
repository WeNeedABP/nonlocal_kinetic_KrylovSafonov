# The tilted zero-birth calibration under the canonical widened selector

Date: 22 November 2026. Authors: `/root/proof_challenge`, with the canonical endpoint realization independently proposed by `/root`.
Identifier: **TCS35**. Status: proved auxiliary instantaneous selector calibration; independent audit requested. No fixed-horizon native sharp family or target counterexample is asserted.

This is an extension of TSL35, exact `655b82ee1bb8f417c61dbd4fc0791d13c7cedf3b`, independently audited at `bc5f7174688577c9646f25126ccf14972320693e` and `632b6485b1643e8be39ce6855b3fb4715c5605c1`. TSL's arbitrary common smooth row does not by itself test DCC's canonical sign selector: for its exactly velocity-flat fields the canonical row is the constant upper endpoint. The following construction repairs precisely that scope issue.

## 1. The strict finite calibration to be preserved

Fix the structural endpoints `0<a<b`, stable order `0<sigma<2`, `ell in (0,1)`, and a power `0<p<=1/4`. TSL sections 1--3 supply finite mutually singular binary spatial priors on the line `(x,0)`, one desired scalar source row `q_target in [a,b]`, and the tilted full-phase Gaussian

    K(x,v)=g_1(v)g_1(x-rho v),              rho!=0,

for which the JSC entropy `N`, its unobserved baseline `U`, and the positive Jensen gap `Z=N-U` have a strict negative passive physical current

    J_passive <= -c_* Z <0,                                  (C1)

where c_* is independent of p in the displayed range after making the finite construction at that p. The initial exponential vectors are `(1,ell)` on binary color zero and `(ell,1)` on color one. The common posterior remains in `[ell/(1+ell),1/(1+ell)]`.

The constant c_* may be decreased a fixed number of times below. All Gaussian and stable marks are the actual ones in TSL. In particular C1 is a full-tail statement.

## 2. Replace each intermediate row by neighboring endpoint atoms

At a source atom x of mass m and binary color i, write

    theta_x=(b-q_target(x))/(b-a).

Split this mass into two atoms of the SAME color at distinct nearby positions `x^- and x^+`, with respective masses `theta_x m` and `(1-theta_x)m`. Prescribe the endpoint rows a and b there. Terms of zero mass may be omitted. Choose the displacement small enough that all the finitely many new source positions are distinct, including between the two colors.

As these displacements tend to zero, both the ordinary Gaussian source arrays and the marked arrays converge with all derivatives on compact output sets to the original arrays. The full observed current converges as well: the JSC Euler tests are uniformly bounded on the fixed posterior interval, their Gaussian backprojections have uniformly bounded second derivatives, and the mark majorant is `C_(p,ell) min(w^2,1)`. Tightness of these finitely many moving source atoms handles the output tails. The baseline is a fixed function of the source vector and total mass, so it is unchanged by the splitting.

Choose a finite split so that its endpoint-row passive current still satisfies, for example,

    J_endpoint <= -(3c_*/4) Z_endpoint <0.                   (C2)

This step uses genuine source mixtures on distinct atoms. It does not assign two different coefficients to the same phase point.

## 3. Tiny bounded velocity curvature realizes the exact canonical endpoints

Choose smooth spatial functions `u_i^0 in [0,1]` with disjoint supports and plateaux equal to one at every atom of color i. Choose smooth `c_i(x) in [0,1]` which equal one at its endpoint-a atoms and zero at its endpoint-b atoms. These finitely many interpolation requirements are compatible with smooth functions. Let

    psi(v)=v^2/(1+v^2),        psi(0)=0, psi(w)>0 for w!=0.

For any H>0 and `0<epsilon<H/2`, define the initial capped fields

    f_i^epsilon(x,v)=H(1-u_i^0(x))
                       +epsilon u_i^0(x)c_i(x)psi(v),
    beta=log(1/ell)/H,
    g_i^epsilon=exp(-beta f_i^epsilon).                      (C3)

These fields are smooth and satisfy globally

    0<=f_i^epsilon<=H,          max(f_0^epsilon,f_1^epsilon)=H.

Indeed the supports of the two u_i^0 are disjoint, and the perturbation is at most `epsilon u_i^0`. Every source atom at v=0 retains its exact original vector `(1,ell)` or `(ell,1)`. Its own height and gray height remain exactly zero.

At an endpoint-a atom of color i, for EVERY nonzero mark,

    delta_w^2 f_i^epsilon(x,0)=2epsilon psi(w)>0,
    delta_w^2 f_(1-i)^epsilon(x,0)=0.                        (C4)

At an endpoint-b atom both second differences vanish for EVERY mark, because its whole velocity fiber has own height zero and other height H.

Therefore the exact DCC-type widened selector

    q_0(z,w)=a if either delta_w^2 f_i^epsilon(z)>0,
             b otherwise                                    (C5)

is exactly a on every mark at every prescribed endpoint-a atom and exactly b on every mark at every prescribed endpoint-b atom. It is a SINGLE common even row. The intended endpoint arrays are thus produced by the actual canonical sign of the actual bounded height pair; they have not merely been assigned externally.

## 4. The instantaneous source and birth costs vanish with epsilon

Extend the fields by free transport,

    f_i^epsilon(t,x,v)=f_i^epsilon(x-tv,v).

Then `Y f_i^epsilon=0` identically. At time zero, for every row bounded by b, the bounded C2 function psi gives the global estimates

    |L_q f_i^epsilon|+J_i^epsilon <=C_(b,sigma) epsilon,
    Gamma_q(g_i^epsilon)+B_(q,g_i^epsilon)
                                  <=C_(b,sigma,ell) beta^2 epsilon^2. (C6)

Here `J_i=(1/2)int |delta_w^2 f_i|nu(dw)`, and B is the ordinary exponential Bregman birth. The collision bounds use the global `min(w^2,1)` paired majorant. The energy/birth bounds use the bounded Lipschitz increment of psi, squared, so they include all small and large marks. Since the height perturbation is at most epsilon and `beta epsilon<=log(1/ell)/2`, the exponential constants are uniform in epsilon.

In particular the full instantaneous upper source with the canonical row, including any fixed curvature reserve, is `O(epsilon)`. The same bound holds for an original fixed row in a narrower stable interval if desired. All sources and true receivers are present; this is not only an estimate at the chosen atoms.

At positive time, the spatial plateaux and interpolation functions enter the velocity dependence. For each fixed smooth stage the complete upper source and paired curvature are bounded on a short strip, with a bound of the form

    C_stage [epsilon+H t^sigma].

Thus a prescribed source constant is available on a sufficiently short interval. Its length is allowed to shrink with H and the spatial stage. No uniform fixed-horizon native construction follows.

## 5. The actual field current converges to the negative passive current

At time zero the observed weighted priors, the posterior, the Gaussian Euler tests, and the baseline VALUE are exactly those of C2, independently of epsilon. Only the actual velocity receiver fields have changed.

At a source atom, the own receiving exponential differs from its sender value by at most

    C_ell beta epsilon psi(w),

and the inactive exponential remains ell. The total JSC Euler tests are bounded on the common posterior interval; the homogeneous source function H_p is Lipschitz there and on the compact rectangle `[ell,1]^2`. Hence the difference between the actual field-current derivative of `Z=N-U` and the passive endpoint-row current obeys

    |J_actual^epsilon-J_endpoint|
       <=C_(p,ell,a,b,K) beta epsilon
                           int psi(w)|w|^(-1-sigma)dw
       <=C_(p,ell,a,b,K,sigma) beta epsilon.                  (C7)

For completeness, the exact difference is the sum of receiving terms

    int mu(dz) int q(z,w) {
       sum_i [g_i(z+Lw)-g_i(z)] phi_i(z+Lw)
          -[H_p(g(z+Lw))-H_p(g(z))]
                         }nu(dw).                            (C8)

The free-transport material terms vanish. Formula C8 retains the actual baseline derivative instead of replacing it by its initial zero value. Its full-tail majorant in C7 is integrable because psi is quadratic at zero and bounded at infinity.

For each fixed p choose epsilon so small that C7 is less than `c_* Z_endpoint/8`. Then the canonical-row ACTUAL field current remains strictly negative at a fixed relative size, whereas the complete instantaneous source, native velocity birth, and true baseline derivative can be made arbitrarily small. Dependence of this epsilon choice on p is permitted. An O(p) relative-current assertion uniform over these data is therefore still contradicted as p tends to zero.

## 6. Literal finite-annular DCC implementation

The hard selector C5 is already Borel and even. To keep the finite-annular construction used by DCC, first choose a symmetric annulus `r_0<=|w|<=R_0` so that replacing the desired b row by a outside it changes the strict current in C2 by less than a fixed portion of its negative margin. The same full paired Gaussian majorant proves this is possible.

On this fixed annulus, C4 has a strictly positive minimum at every endpoint-a atom. Smooth the positive-sign selector with a threshold much smaller than that minimum, chosen with value zero at zero and value one above the threshold. At the source atoms the resulting row is exactly a at the a atoms and exactly b at the b atoms throughout the annulus; it is the full constant a row outside. The b atoms have exactly zero curvature, so their row remains b on the annulus. The global source and birth estimates C6 are unchanged, since they hold for every bounded row.

This is a full constant stable background plus a bounded finite-rate common excess. It has the ordinary finite-proposal realization. The threshold may be chosen after epsilon and the annulus; no structural lower threshold is asserted. The actual field-reaction difference is still bounded by C7. With the annulus and epsilon chosen in this order to preserve the strict margins, the negative relative current survives on an honest finite-annular DCC-type law.

## 7. Scope of the selector test

TSL alone used an arbitrary common row. C3--6 now show that the canonical sign selector can reproduce the same adverse observed arrays with arbitrarily small instantaneous height, curvature and exponential-birth cost, while retaining exact own zero heights at the initial sources.

This excludes a repair of the instantaneous relative Jensen-gap current based solely on canonical row selection plus those instantaneous budgets. It does NOT show that the selected finite source population is reachable from the prescribed two native anchors with their ancient unit sharp modulus, their exact barriers, and a fixed future source interval. Those history and sharp-geometry requirements remain possible load-bearing resources. The original Holder target is not contradicted.
