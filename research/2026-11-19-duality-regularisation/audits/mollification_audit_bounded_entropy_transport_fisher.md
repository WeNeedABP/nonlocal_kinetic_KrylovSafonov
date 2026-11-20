# Audit of the bounded-entropy physical transport and Fisher leg

Date: 2026-11-19. Auditor: /root/kinetic_mollification.
Candidate read completely:
../notes/duality_bounded_entropy_physical_transport_fisher.md,
Git blob a05f02b63c31b004a8515f623612d08cbdb1e325.

Verdict: NO_GAP_FOUND in the stated fixed-direction, fixed-velocity-scale
physical/auxiliary ledger and its honest killed-cohort consequence.
This is an independent reconstruction, not formal verification.

Complete inputs read: BE, 2a6ee3a3b7b6122b53bd7e9b89723665b355f978,
and its audit 1b08747261e650da5ef65f6cc2dbcc4ad2b67104; KG,
53f86b5832e0701e60a8f23cdbc1385388faf3ae, and its K1--K17 audit
b414519d473f8a3444a11af50136d993164fbe8f. The external affine tensor
estimate after KG K17 is not needed for the candidate audited here.

## 1. The scalar perspective keeps the actual velocity carrier

For E=W integral f^2/g, differentiating twice on signed measure
directions gives exactly

    D2E[zeta,zeta']=2W integral
                (f_zeta-r g_zeta)(f_zeta'-r g_zeta')/g,
    r=f/g.

For zeta=U_j nu, the positive-kernel Cauchy estimates give
f_zeta^2<=f f_(U_j^2 nu) and g_zeta^2<=g g_(U_j^2 nu).
Thus, after splitting the square, the two terms are bounded by
r0 integral U_j^2 dnu and r0^2 integral U_j^2 dnu, respectively.
This proves F4 with its factor 4W. No moment under a Bessel-modified
prior replaces the actual nu moment.

At m epsilon^2=1 the ratio r0 and all scalar normalizations are
structural. The first variation u has the displayed bounded norm,
and homogeneity gives integral u dnu=E. Differentiating
beta=E/(F_delta rho) gives exactly F5. Its centered factor
u/F_delta-beta has zero nu mean and bounded variance, proving the
second-moment bound for dot beta.

## 2. The complete outer Hessian and velocity estimate

Along a linear measure direction write dot rho=r and dot beta=b'.
Then

    beta''=D2E/(F_delta rho)-2r b'/rho.

Substituting this into the second derivative of
G(rho)(1+beta)^2 gives a mixed coefficient
4(G'-G/rho)(1+beta)=4rho w'(1+beta), exactly F6.
The remaining E Hessian coefficient is
2G(1+beta)/(F_delta rho)=2w(1+beta)/F_delta.
The terms lost by treating beta as an independent affine variable
have therefore NOT been omitted.

For the declared weight,

    G''rho^2=alpha(alpha+1)[kappa/(rho+kappa)]^2 rho w,
    rho w'<=alpha w.

On U_j nu, dot rho=rho mean(U_j) and |dot beta|^2<=C mean(U_j^2).
Every scalar Hessian term is consequently bounded by
C w integral U_j^2 dnu, including the mixed term by Cauchy.
F4 controls the remaining E term. Summing the components gives F7
with constants independent of rho,kappa,epsilon and the spatial blur.
The density weight is retained; replacing its numerator by an ordinary
moment is permitted only through w<=1.

The positivity of this Hessian follows either directly from BE's
positive outer quadratic plus D2E>=0, or from the convex increasing
composition. The fixed-direction hypothesis is necessary for this
velocity-leg bound. The candidate correctly does not assign the same
bound to the singular second variation of an adaptive maximum.

## 3. Physical transport has the claimed sign and full Hessian

At positive spatial blur, the actual transport component is
partial_t nu_y=-sum_j partial_j(U_j nu_y). Pair it with the exact
first variation of H_local and integrate by parts. Differentiating
that first variation in y is its Hessian applied to partial_j nu_y.
This gives

    T_H=sum_j integral D2H_local[U_j nu_y,partial_j nu_y]

with the POSITIVE sign in F11. There is no replacement of U_j by a
conditional mean. Cauchy for the full positive Hessian and F7 yield
F12 with precisely M2_w and D_aux as carriers.

The common auxiliary spatial heat equation gives
partial_s H=-D_aux. BE's scalar perspective defect forms part of
this same Hessian; retaining only its ratio Fisher would leave other
mixture directions unpaid. The candidate explicitly retains it all.
At fixed positive spatial blur, Gaussian score Cauchy also bounds the
spatial tangent terms by a constant times mass over the blur squared.
This supplies a direct finite-scale approximation justification.
Cutoffs, velocity-tail truncation and lower semicontinuity then give
the asserted finite-moment scope. The transport boundary error uses
an actual first moment, supplied by the stated second moment; no
position moment is introduced.

## 4. Full original collision and literal exit source

At a current-position observation, an original velocity mark leaves
the spatial mass rho unchanged. The derivative of H_local with
respect to E is 2w(1+beta)/F_delta, proving F13. Conditioning the
original row on the Gaussian-observed position and original velocity
preserves its increment evenness and interval. No source--receiver
symmetry is used.

At the matching scalar scale, u is bounded and has velocity Hessian
bounded by C epsilon^(-2). Integrating the minimum of its quadratic
small-mark and bounded outer-mark estimates gives epsilon^(-sigma).
This proves F14, including all original tails. The signed alternative
F15 is obtained by the same positive prefactor applied to the scalar
collision estimate; its large-deficit term has not been declared
negative.

For the source derivative, G'<= (1+alpha)w and the bounded scalar test
in BE B20 give the POINTWISE bound F16. Its Gaussian spatial factor
is independent of the receiving velocity. At a true exit mark,
integrate that factor at (X,V+w) against the actual sending prior:
it is exactly integral rho(y)w(rho(y))dy=R_w. The radial large-mark
rate is C Lambda(R epsilon)^(-sigma). This proves F17 on the true
postjump state, with no global density maximum, omitted overshoot,
or extra spatial-noise inverse power.

## 5. Honest cohort scaling and the positive auxiliary clock

KG's no-large-mark alive record is a past event. Its compensated
small-mark martingale yields the stated actual second moment, hence
M2_w<=C_R M epsilon^2, while R_w<=M. These bounds concern the same
alive law and do not preserve a compensator after future conditioning.

For an auxiliary heat speed A, F12 and Young give
|T_H|<=A D_aux/2+C M2_w/A. Combining with the actual collision and
exit bounds proves F19. Taking A=h epsilon^2 and epsilon^sigma=h,
each adverse integrated term is of order M over the h-long interval.
The added Gaussian variance is 2Ah=2h^2 epsilon^2. With the alternative
A=(L^2/2)h epsilon^2 it is exactly L^2 h^2 epsilon^2, so the earlier
relative-gap blur is not silently reduced.

The bounded entropy at birth is at most 4M. An initial positive
spatial blur can decrease to zero using this upper bound and Fatou
for nonnegative dissipation; no finite Shannon entropy of the initial
spatial law is assumed. The final bound is critical at the natural
fresh-cohort scale, as the candidate states.

## 6. Limits of the audited result

The relative moment M2_w<=C epsilon^2 R_w does not follow from the
ordinary moment bound, and is not used. Adaptive direction maxima
have an additional Hessian issue for physical transport. A backward
auxiliary heat clock reverses the dissipation sign. The ledger gives
no zero-noise boundary estimate, long-history improvement, terminal
spatial density or target closure. These obligations remain explicit
in the frozen candidate.
