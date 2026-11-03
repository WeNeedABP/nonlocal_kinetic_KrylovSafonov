# Raw conservative moment charts without a velocity cutoff

Date: 3 November 2026. Author: `/root`.
Status: auxiliary theorem; independent audit requested.
The target and the fixed deadline 04:09:12 UTC are unchanged.

## RCC1. Scope and hypotheses

This note gives the no-cemetery, no-time-stretch specialization of the
own-chart entropy calculus for a genuinely conservative positive law.
It also pays the threshold-integrated horizontal current without a
velocity-support bound. This is the missing direct normal-lift detail
in LMT5; it does not identify a tagged source cohort with a positive
subcurrent of that lift.

There is ONE physical position x and scalar physical velocity v. On a
finite slab I=[s,b], let nu_t(dx,dv) be a finite positive phase law with
constant mass M. Assume the following actual-law regularity, which is
available in LMT's bounded-jump finite-moment scope:

1. The phase law is narrowly continuous, its first velocity moments
   are uniformly integrable, and its spatial marginal is nonatomic
   at every time. Genuine one-sided endpoint laws may be used.
2. The first position moment is finite locally uniformly in time,
   and sup_t integral v^2 nu_t is finite.
3. Its mass, momentum and second-moment measures rho,j,P satisfy

       partial_t rho + partial_x j = 0,
       partial_t j + partial_x P = 0.                 (RCC1)

4. In the slab the phase equation has the ORIGINAL retained even
   bounded-jump generator L_K and a finite signed phase source Q:

       (partial_t+v partial_x)nu = L_K^*nu + Q.         (RCC2)

   All marks of this retained generator occur. Its increment row obeys
   the usual upper stable bound and has a fixed finite jump cutoff.
   Hence integral w^2 K(t,x,v,w)dw is bounded. No symmetry in the
   source and receiving velocities is assumed.
5. For each eta in C_c^2(R), the entropy source

       s_eta(dt,dx)=integral L_K eta(v)nu_t(dx,dv)dt
                                  + integral eta(v)Q(dt,dx,dv)

   has a time density with |s_eta(t,.)|(R)<=A_eta<infinity.

The measure Q itself may be kept as a finite measure in the normal-
current assertion. At an endpoint carrying a source atom one must state
the chosen side and retain that atom as a boundary face. In the LMT/PCT
applications Q is absolutely continuous in time, so this ambiguity
does not arise. The constants below are uniform in the observation
scale. They are NOT claimed uniform in A_eta or in a source-age h.

## RCC2. The actual raw convex chart

Define

    H(t,x)=integral (x-y)_+ rho_t(dy).

The first position moment makes H finite. Integrating the two genuine
moment equations gives

    H_x(t,x)=rho_t((−infinity,x]),
    H_t(t,x)=−j_t((−infinity,x]),
    D^2 H = [[P,−j],[−j,rho]] >= 0.                   (RCC3)

The integration constants vanish at spatial minus infinity; this can
be checked first with compact approximations to the hinge and then by
the stated moments. The matrix is positive because it is the integral
of (v,−1) tensor (v,−1) against the positive phase law.

Extend the phase law before s and after b by free streaming from the
genuine corresponding endpoint law. The extended first two moment
equations remain conservative, with no artificial endpoint source.
On each finite extended time interval its moments stay finite. The
bound on grad H depends only on M and sup_t integral |v|nu_t, including
the endpoint extensions; it is global in x and time in the almost-
everywhere/subgradient sense. Nonatomicity and the stated continuity
give continuous cumulative rho and j on the ACTUAL slab, so H is C^1
there. Free streaming may focus at a time OUTSIDE that slab; no global
C^1 or globally single-valued forward gradient is assumed for the
extension. The extension is used only for its global convex resolvent;
the actual slab faces are retained below.

Convolve the FULL extended phase law, H, all entropy fields, and the
FULL physical current with the SAME positive smooth base kernel. One
may use a positive spatial Gaussian and a compact positive time kernel.
In the following exact formulas all quantities have this common
observation scale, which is temporarily suppressed. Write

    M_H = [[P,−j],[−j,rho]],
    pi = rho P−j^2 = (1/2) integral (v−w)^2 nu(dv)nu(dw),
    A = Id+M_H,
    J = det A = 1+rho+P+pi.                            (RCC4)

At positive observation scale S=Id+grad H is a smooth global
diffeomorphism, its inverse G is 1-Lipschitz, and its displacement is
uniformly bounded. For the limiting convex H the global resolvent
G=(Id+partial H)^(-1) is still single-valued and 1-Lipschitz. On the
image of the ACTUAL slab it inverts the continuous injective forward
map S=Id+grad H. The smooth inverse maps converge locally uniformly
to G; the forward maps converge locally uniformly on the actual slab
where its gradient is continuous. No assertion about a single-valued
forward map at an exterior free-stream focusing point is needed.

It is essential that no varying physical cutoff or history tag be
inserted into JUST the current before this convolution. Such an
asymmetric tag would change the pair numerator. Restricting the smooth
current after the common convolution is legitimate, with its actual
cutoff and time faces retained.

## RCC3. Compact entropy chains without a velocity cutoff

For eta in C_c^2(R), supported in [−L_eta,L_eta], put

    rho_eta = integral eta(v)nu(dv),
    j_eta = integral v eta(v)nu(dv),
    C_eta(t,x) = integral_(y<=x) eta(v)nu_t(dy,dv),
    G_eta(t,x) = integral_(y<=x) s_eta(t,dy).

Thus (C_eta)_x=rho_eta, (C_eta)_t=G_eta−j_eta and
|G_eta|<=A_eta, including after positive convolution. The pullback
c_eta=C_eta composed with G satisfies the exact adjugate identities

    (c_eta)_y1 = [G_eta(1+rho)−j_eta−ell_eta]/J,
    (c_eta)_y2 = [G_eta j+rho_eta+I_eta]/J,             (RCC5)

where, with dLambda=(v−w)^2 nu(dv)nu(dw)/2,

    ell_eta = integral [eta(v)−eta(w)]/(v−w) dLambda,
    I_eta = integral [v eta(w)−w eta(v)]/(v−w) dLambda.
                                                               (RCC6)

The diagonal expressions are eta'(v) and eta(v)−v eta'(v).
Algebraically ell_eta=rho j_eta−j rho_eta and
I_eta=P rho_eta−j j_eta. These identities include every physical
velocity, not only the support of eta.

Both pair integrands are uniformly bounded. The first is bounded by
Lip(eta). For the second, if eta vanishes at both endpoints its affine
interpolant at zero vanishes. Otherwise choose a nonzero endpoint v
inside the support and write it as eta(v)−v times the secant slope.
Consequently

    |ell_eta| <= Lip(eta) pi,
    |I_eta| <= [||eta||_infinity+L_eta Lip(eta)] pi.    (RCC7)

This is a uniform bound even if the OTHER endpoint velocity is
arbitrarily large. Also

    |rho_eta|<=||eta||_infinity rho,
    |j_eta|<=L_eta||eta||_infinity rho,
    |j|<=sqrt(rho P)<=(rho+P)/2.

Since (1+rho)/J<=1, pi/J<=1 and |j|/J<=1/2, RCC5 gives

    ||grad c_eta||_infinity <= C_eta(1+A_eta).          (RCC8)

The constant is independent of the observation scale and requires no
velocity cutoff. Local uniform convergence identifies the limiting
c_eta on the image of the ACTUAL slab with the actual C_eta composed
with G. The same construction gives a Lipschitz extension across any
resolvent fibers outside that image; an exterior atomic cumulative
function is not identified with its pointwise composition there.
Thus RCC8 is a genuine Lipschitz chain rule on the needed chart.

## RCC4. The entire threshold current has bounded horizontal base density

For a physical threshold a let

    h_a=(rho_<a,j_<a),
    rho_<a=integral 1_(v<a)nu(dv),
    j_<a=integral v 1_(v<a)nu(dv).

The smooth chart push has horizontal density

    hhat_a = A h_a/J.                                 (RCC9)

Fix a compact threshold interval [−L,L]. The identity part obeys
|h_a|<=rho+sqrt(rho P)<=C J. For the moment part there is an exact
symmetric formula

    M_H h_a = (1/2) integral (v−w)
       (v 1_(w<a)−w 1_(v<a), 1_(v<a)−1_(w<a))
                                              nu(dv)nu(dw).      (RCC10)

Take v>w and W=v−w. The integrand before its factor one-half is zero
for a<=w, is W(v,−1) for w<a<=v, and is (W^2,0) for a>v.
The last region has threshold length at most 2L. On the straddling
region its intersection length l is at most min(W,2L), and nonempty
intersection implies |v|<=L+W. Hence

    W(|v|+1)l <= (L+1)W^2+2L W^2.

Symmetry gives the global estimate

    integral_(-L)^L |M_H h_a|da <= C_L pi,
    integral_(-L)^L |hhat_a(y)|da <= C_L.             (RCC11)

In particular the horizontal variation of the chart current has
bounded density with respect to TWO-DIMENSIONAL BASE Lebesgue measure,
after integration in threshold. No joint density in (y,a) is asserted.
The threshold integration itself supplies the second velocity gap;
there is no first-gap truncation loss at large v or w.

## RCC5. Full original-row normal lift and genuine pushback

Let eta_a(v)=(a−v)_+ and

    W_a(dt,dx)=integral L_K eta_a(v)nu_t(dx,dv)dt.

Evenness makes W_a nonnegative. Tonelli and the exact one-dimensional
hinge identity give

    integral_R L_K eta_a(v)da
                         =(1/2)integral w^2 K(t,x,v,w)dw.        (RCC12)

Thus the full vertical mass is finite on finite slabs. The physical
threshold current is

    T=(rho_<a,j_<a,−W_a),
    div T=Q(v<a)da,                                    (RCC13)

with the genuine time endpoints and any chosen localization faces.
RCC13 is a distributional identity: a separate finite variation bound
for partial_a W is NOT required and is NOT asserted for infinite-
activity small marks. It is the full current whose boundary is finite.

Push the commonly smoothed current by Phi(t,x,a)=(S(t,x),a).
RCC11 pays its horizontal mass on compact chart sets. Because Phi is
base-only, it preserves the vertical direction, its negative sign,
and the mass of the positive measure W. The push of the finite actual
boundary stays finite. Restriction to a compact chart region after
this push introduces only the usual, explicitly retained cutoff face.

One can also retain the original slab endpoints precisely: first
convolve the full extended current and chart together, then restrict
that smooth current to s<=t<=b and push it. Its time faces are the
actual convolved rho_<a(s) and rho_<a(b), without derivatives of S.
Their masses are bounded by 2LM. Narrow endpoint continuity gives
their genuine weak limits after the continuous chart maps. At source
atoms the separately specified one-sided convention applies. Compact
spatial localization can be made after the chart push, so no hidden
preconvolution spatial tag enters RCC10.

Local normal-current compactness now gives a limiting own-chart normal
current That with negative vertical component. Its entire marked
source boundary is the limit of the corresponding actual pushes.
The map Psi(y,a)=(G(y),a) is Lipschitz. The inverse maps at observation
scale converge locally uniformly to Psi with a uniform Lipschitz
constant. The straight-line Lipschitz homotopy estimate, using the
already bounded current and boundary masses, identifies

    Psi_# That = T.                                    (RCC14)

This is the same inverse-resolvent argument used in CBL/FSC/OCC.
It proves actual physical pushback; it is not a declaration that
direct pushforward by an arbitrary nonsmooth forward S is available.
Different subsequential lifts are not declared equal unless the
additional uniqueness argument for that quantity is supplied.

## RCC6. Entropy-current product rule and exact work

The function c_eta is Lipschitz and independent of a. By RCC11 its
smooth base gradients converge almost everywhere against the
horizontal variation when c_eta itself is mollified in the chart.
The vertical derivative is zero, including on any singular vertical
part. Therefore the normal-current product rule for c_eta That is
legal. At common positive observation scale its work is exactly

    grad c_eta dot hhat_a
       = [G_eta rho_<a + rho_eta j_<a − j_eta rho_<a]/J.          (RCC15)

Indeed grad c_eta=(A^(-1))^T grad C_eta and hhat_a=A h_a/J.
This exact cancellation is often preferable to estimating RCC5
term by term. The active pair term in RCC15 uses both endpoint
weights of the SAME law nu. There is no cemetery contribution.

For an observation sequence, local uniform convergence of c_eta and
weak convergence of the normal currents AND THEIR ACTUAL BOUNDARIES
identify the distributional limit of the WHOLE work by this product
rule. They do not justify splitting that work into unrelated weak
products. No source-to-pair anchor or tangency is inferred from finite
normality alone.

## RCC7. Application to the actual LMT/PCT law

For LMT, let W=B mu with B=kappa a_h+D, kappa=exp[c(t−s)] and
D=C−lambda_0 kappa>=1 on a slab of length ell/c. Its positive path
martingale defines an ACTUAL law with precisely these marginals. Its
moment source is zero because

    Q=c kappa[beta_source,post^P−lambda_0 mu_t dt]

has zero zeroth and first velocity moments. Its total phase variation
is at most 2lambda_0(exp(ell)−1). The source-by-source original
chronology pays a uniform second velocity moment and first position
moment; the same compensation mechanism already appears in inherited
LVC, and is explicitly applied to this actual source in LMT5.

LMT16 gives A_eta<=C_eta(1+c). All hypotheses above are therefore paid
for every fixed h in LMT's explicit bounded-jump whole-graph scope.
The raw moment chart and its compact entropy chains need no auxiliary
velocities, no physical velocity stopping and no time stretch. Their
compact entropy Lipschitz bounds are O_eta(1+c). The actual source
budget integrated over the short slab is O_eta(1).

PCT supplies the same conservative moment identity and source budget
for the terminal pure-source marginal. Its terminal density may vanish
on paths with no distinguished source, and its conditional added row
may diverge at the right endpoint. The positive terminal-density
construction and its one-event distinguished source pay existence
directly; RCC uses the original K plus the finite Q, so it needs no
uniform bound on that conditional enhanced row. Nonatomic marginals
and the needed moment bounds are inherited by this actual tilted law.

For LMT there is also an enhanced-row threshold current. The ORIGINAL
current in RCC13 equals that enhanced current plus the positive
vertical correction c kappa L_jA eta_a mu. The correction is a finite
normal pure vertical current because the source annulus has finite
integral |w|j_A(w)nu(dw). This equality preserves all phase-boundary
terms. It is NOT a positive-subcurrent relation between the two
three-component currents.

## RCC8. Exact remaining obligations

The result does not bound h-dependent entropy Lipschitz constants
uniformly, does not give a Lipschitz transition to the old chart, and
does not identify the born-only current with a positive normal
subcurrent of the total lift. LMT/PCT identify the original future in
an actual marked path law; a geometric cohort in a decomposition of
That still needs its own identification with that original future.
Likewise, neither the logarithmic source additive-constant gate nor
the unrestricted kinetic Holder estimate follows from RCC.

The concrete next interface is the asymmetric tag-difference pressure
for that actual born flag, or an independent same-law source entropy
argument that avoids this restriction entirely.

## Dependencies

- LMT: `entropy_linear_age_martingale_tilt_chart.md`.
- PCT: `copy_terminal_pure_source_cohort_tilt.md`.
- OCC: `entropy_owned_chart_compact_entropy_calculus.md`.
- CBL/FSC: inverse-resolvent current compactness with exact boundaries.
- MI: inherited finite-source interaction estimate; it is not newly
  claimed here. RCC11 is the stronger pointwise chart base-density
  estimate in this conservative no-cutoff scope.

All algebra and estimates above were derived directly from the stated
physical moment and phase equations. No new external theorem about the
unrestricted kinetic equation is used.
