# A convex correction and finite binary lift for individually stopped populations

Date: 3 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary candidate; independent audit requested.

This note pays a particular stopped binary-current lift. It uses an
explicit auxiliary continuation after each genuine individual stop and
an explicit correction to the momentum potential. It does not insert
the old full-population Hessian after stopping, identify a general
source-age entropy weight with the binary tag, or assert a weak-Sard
tangency conclusion.

## CBL1. Original input and the auxiliary continuation

Use the two original scalar populations, labels I=0,1, sharp profile,
and individual stops of FSG. Fix K,R,T and let alpha decrease with
`alpha<=1/(8K)`. Initial phase supports are uniformly bounded. For
each individual let kappa be its own fidelity/velocity death, capped
at T. Before kappa it is the ORIGINAL path and `|V|<=R`.

Choose one cemetery velocity `v_*=3R`. Define

    Y_t = X_t                         for t<=kappa,
    Y_t = X_kappa+v_*(t-kappa)         for t>kappa,
    A_t = V_t                         for t<kappa,
    A_t = v_*                         for t>=kappa.

Thus Y is continuous, `Y'=A` at ordinary times, and `|A|<=3R`.
The label I remains its original immutable binary value. The cemetery
continuation is AUXILIARY and has no original full receiving row.
The original death time and complete post-death velocity `V_kappa`
remain recorded marks; the formulas below retain them explicitly.

Mix the two populations with equal weights, and let rho,j,P denote
the ordinary spatial measures of `1,A,A^2` for this mixed law.
Two independent copies of the mixture have the original independent
opposite-color FSG law on their common active portion.

Choose a smooth bounded function psi_R which is the identity on
`[-4R,4R]`, has magnitude at most `C R`, and satisfies the usual scaled
first- and second-derivative bounds. Increment evenness and the full
upper row give, uniformly at every original base point,

    |L_K psi_R|<=C R^(1-sigma),
    Gamma_K(psi_R)<=C R^(2-sigma).                    (CBL1)

For example, split at |w|=R; use the centered second derivative for
the first bound at small marks and boundedness at large marks.
This is valid for EVERY `0<sigma<2`, without a first moment of V.

The exact pathwise relation is

    A_t=psi_R(V_(t wedge kappa))
                +[v_*-psi_R(V_kappa)]1_(t>=kappa).   (CBL2)

Immediate deaths are handled by the corresponding initial transfer;
deaths at the final time are handled by the terminal transfer. In
ordinary open time intervals CBL2 is literal. These conventions keep
the original initial and post-stop marks instead of assigning them a
pre-jump value.

## CBL2. The finite momentum source and the full original receiver formula

The original bounded-test Dynkin identity in CBL2 gives

    partial_t rho+partial_x j=0,
    partial_t j+partial_x P=b,                       (CBL3)

where, on open time intervals, the signed drift measure is

    b(dt,dx)=E[1_(t<kappa) L_K psi_R(V_t)
                                      dt delta_(X_t)(dx)]
       +E[(v_*-psi_R(V_kappa))
                            delta_(kappa,X_kappa)(dt,dx)]. (CBL4)

Use the predictable before-stop flag when writing the underlying jump
integral; it includes an exit-causing jump. The second term in CBL4
then transfers its genuine POST-jump bounded readout to v_*. It is
not `v_*-V_(kappa-)`. The true velocity V_kappa, including any large
overshoot, is the argument of psi_R.

Let beta be the positive time measure

    beta(dt)=E[1_(t<kappa)|L_K psi_R(V_t)|dt]
                +E[|v_*-psi_R(V_kappa)|delta_kappa(dt)].

It dominates the time projection of |b| and obeys

    beta([0,T])<=C[R+T R^(1-sigma)].                 (CBL5)

No moment of the unbounded true exit velocity is used. This is a
bounded readout of the exact mark, not a change to its original law.

There is also a complete bounded-test formula. Let eta be smooth on
a neighborhood of the entire bounded image of psi_R and of v_*, or
choose any smooth bounded extension to that range. Set
`eta_tilde=eta circ psi_R`. The actual receiver source plus transfer is

    Q_eta(dt,dx)
       =E[I 1_(t<kappa)L_K(eta_tilde)(V_t)
                                         dt delta_(X_t)(dx)]
         +E[I(eta(v_*)-eta(psi_R(V_kappa)))
                           delta_(kappa,X_kappa)(dt,dx)]. (CBL6)

Both terms are retained. On the active velocity interval psi_R is the
identity; in the receiving integral the ORIGINAL full row acts on
the displayed bounded composed test at EVERY mark. In particular no
large-mark receiver is silently removed. Formula CBL6 is the exact
source of the auxiliary law, rather than a claim that its row remains
original after death.

## CBL3. Repair the convex potential with the paid source

Let

    H(t,x)=E (x-Y_t)_+,
    C(t)=integral_(s<=t) (t-s) beta(ds),
    F(t,x)=H(t,x)+C(t).

Use a fixed finite time extension when convolution approaches an
endpoint; equivalently localize first inside `(0,T)` and retain the
initial/terminal faces of CBL6 separately. All positions and auxiliary
velocities are bounded on such a finite extension.

The continuity and momentum equations CBL3 give distributionally

    H_xx=rho,       H_tx=-j,
    H_tt=P-B,
    B(dt,x)=b(dt,(-infinity,x]).                     (CBL7)

Here B is a signed measure in time with a bounded measurable cumulative
spatial factor. Its density with respect to beta in time has absolute
value at most one, for almost every x. Therefore

    D^2 F = [[P,-j],[-j,rho]] + [[E,0],[0,0]],
    E(dt,dx)=beta(dt)dx-B(dt,x)dx,
                     0<=E<=2 beta(dt)dx.            (CBL8)

The first matrix is the positive semidefinite moment matrix of `(A,-1)`
at the ordinary spatial law. The second is positive semidefinite.
Consequently F is convex. Its gradient is bounded on finite windows:
`|H_x|<=1`, `|H_t|<=3R`, and `|C'|<=beta([0,T])`.

This is the explicit stopped-matrix source correction. The uncorrected
hinge H is not asserted convex. The added E is not asserted to vanish;
it will be paid as a separate term in the lift mass.

## CBL4. A finite physical binary threshold current

For threshold a, let `eta_a(v)=(a-v)_+`. For a bounded threshold strip
`|a|<=L`, choose L>4R. Use smooth convex approximations and then the
usual integrated hinge limit in CBL6. At an active base V,

    L_K(eta_a circ psi_R)(V)
       =eta_a'(V)L_K psi_R(V)
          +integral [eta_a(psi_R(V+w))-eta_a(V)
                    -eta_a'(V)(psi_R(V+w)-V)]K(dw).

The bracket is nonnegative, and its integral over ALL a is
`|psi_R(V+w)-V|^2/2`. Thus CBL1 and the bounded transfer yield

    integral_(|a|<=L) |Q_(eta_a)|(dt,dx) da
       <=C[L beta([0,T])+T R^(2-sigma)+L R].         (CBL9)

The possible negative part of Q is retained. No unbounded hinge is
applied directly to a true exit mark when sigma<=1.

Write the physical binary threshold current in coordinates `(t,x,a)`
as

    T^I=(rho_I^{<a}, j_I^{<a}, -Q_(eta_a)),
    rho_I^{<a}=E[I 1_(A<a) delta_Y]dt,
    j_I^{<a}=E[I A 1_(A<a) delta_Y]dt.               (CBL10)

Differentiating the exact hinge balance in a gives its divergence
equal to the actual initial and terminal threshold faces. Smooth
localization in t,x,a adds only the usual paid cutoff boundary. The
horizontal part has finite mass because A is bounded; CBL9 pays the
vertical part. Thus T^I is locally normal with finite boundary, including
all genuine death-to-cemetery transfers in its vertical source.

Replacing I by 1 gives the corresponding uncolored current. This does
not introduce a posterior age tag or a derivative of a spatial color
representative.

## CBL5. The binary Hessian term has a uniform spatial-observation bound

First convolve all physical measures and the potential in x by the SAME
Gaussian g_e. At an observed point (t,x), disintegrate the one mixed
posterior of `(A,I)`. Write rho_e for its density and let `(A',I')` be
an independent copy of that same posterior. The moment part of CBL8
times the observed horizontal current is exactly the EMD4 algebra
with B=I and velocity A. On `|a|<=L`, bounded auxiliary velocities give

    integral | [[P_e,-j_e],[-j_e,rho_e]]
                   (rho_(I,e)^{<a},j_(I,e)^{<a}) | da
       <=C_(L,R) rho_e^2 E[(A-A')^2
                                  +|A-A'||I-I'|].  (CBL11)

This uses the full two-component Hessian product; its first-component
quadratic term is not discarded. Integrating x converts the right side
to the genuine two-copy Gaussian tube with variance doubled.

Here are uniform bounds for ALL parts of that tube.

1. **Both copies active, quadratic term.** Drop survival in the positive
   BPT tube estimate for the corresponding original pair. Since
   `|A-A'|<=2R`, BPT's exponent `1+q<2` controls the quadratic weight.
   This works for either pair of labels and is uniform in alpha.
2. **Both copies active, binary-difference term.** It vanishes for equal
   labels. For opposite labels, FSG13 pays the linear tube on
   `|X-X'|<delta_x/2`. Outside that fixed tube the Gaussian kernel is
   uniformly bounded as e decreases, and `|A-A'|<=2R`; its remaining
   ordinary-time contribution is bounded. Thus the full Gaussian
   linear term is paid.
3. **One copy in the cemetery and the other active.** The relative
   velocity has one fixed sign and magnitude at least 2R until the
   second death. Their relative position is strictly monotone on that
   interval. For ANY probability density g,

       integral g(Y-Y')|A-A'|dt<=1.

   The quadratic term costs at most an additional factor 4R. The
   difference of the binary labels costs at most one. This monotone
   interval is not an assumed BPT estimate for an artificial row.
4. **Both copies in the cemetery.** Their velocities are the same v_*,
   so both displayed weights vanish.

Consequently the integrated right side of CBL11 is bounded by a finite
constant `C_(K,R,T,L)`, uniformly in e and alpha. The constant can be
large as K increases; no uniform K-limit is claimed.

## CBL6. The correction and time atoms have a separate finite payment

The extra time-diagonal term in CBL8 acts only on the first component
of the horizontal current. Its time-smoothed density satisfies

    E_(e,d)(t,x)<=2 (beta*chi_d)(t).

The observed nonnegative first current component is at most the
observed total rho, whose x integral is at most one (or a fixed bound
after endpoint extension). Hence

    integral_(|a|<=L) dt dx E_(e,d)(t,x)
                                 rho_(I,e,d)^{<a}(t,x)
                          <=4L beta([0,T]),          (CBL12)

up to the same fixed extension factor. This remains valid for atoms of
beta. There is no evaluation of an ordinary-time posterior on an
unpaid singular drift-time measure.

Time smoothing needs an order of limits. If both observations were
kept at unrelated times, FSG's SAME-time clearance would not directly
apply. Fix e first. Spatially smoothed moment and horizontal fields
are uniformly bounded in (t,x), with bounds depending on e and R,
and have compact spatial support after harmless localization. Their
time convolutions converge in L1 as d decreases. Thus their products
converge in L1 for fixed e, and the moment part of CBL11 is recovered.
Choose `d=d(e,alpha)` small enough that this product error is at most
one, or any prescribed vanishing number. CBL12 is already uniform in
d. This sequential diagonal gives the uniform bound without claiming
a same-time clearance for different physical times.

## CBL7. The normal binary lift and its exact scope

Smooth F in both t and x using the preceding diagonal, and set

    S_(e,d)(t,x)=(t,x)+grad F_(e,d)(t,x).

Each map is smooth and injective, with a 1-Lipschitz inverse, because
F_(e,d) is convex. Extend it by the identity on threshold a. Push the
ENTIRE synchronized observed current T^I and its boundary through
this map. The original horizontal part is bounded; CBL11 pays the
moment Hessian part; CBL12 pays the added diagonal part. The vertical
component is unchanged as a vector, so CBL9 pays it. Pushforward of
the zero-current boundary preserves its total-variation bound.

All relevant images lie in one compact region after localization,
since the positions, auxiliary velocities, and gradients of F are
uniformly bounded. Normal-current compactness therefore gives locally
normal subsequential binary lifts with the same fixed-K,R mass bound.
This remains true along a sharp family alpha decreasing to zero:
all constants used above are uniform in alpha, and the genuine
post-stop marks and transfer measures are retained as part of the
joint subsequential data.

There is a precise physical projection for this limiting lift. Extract
also a locally uniform limit of the convex potentials, after fixing
their additive constants; their Lipschitz constants are uniformly
bounded. On a larger fixed convex chart box, use the associated global
convex Lipschitz extension by supporting affine functions. The inverse
maps of `Id+grad F_(e,d)` converge locally uniformly, along a subsequence,
to the 1-Lipschitz resolvent of the limit's convex subgradient. Indeed,
every limiting graph pair satisfies `y-x in partial F(x)`, which has
at most one x for each y by monotonicity. This proves uniqueness of
the inverse limit without requiring differentiability of F.

Pushback of the limiting normal current by this resolvent is the
limiting physical current. One may justify this using the straight
homotopy between two uniformly Lipschitz inverse maps: its current
mass is bounded by their uniform distance times the uniform current
mass, and its boundary term has the analogous boundary-mass bound.
Thus replacing the inverse maps by their uniform limit creates a
vanishing flat error. For the fixed limiting Lipschitz map, smooth
uniform Lipschitz approximation gives the same passage by the same
homotopy bound. At every positive smoothing the inverse pushback is
exactly the observed physical current, which converges to the physical
current retained in the joint subsequence. No arbitrary Borel color
representative is evaluated on a collapsed chart fiber in this argument.

The result pays the following specific obligation: a binary current
of the individually stopped family has a finite normal lift after an
explicit cemetery continuation and an explicit convex momentum-source
correction. It does NOT reuse the unmodified old Hessian, lose its
fresh-partner terms, or assume singular-current restriction normality.

Several further claims remain unproved and are not consequences of
this construction:

* The source after an individual death is the displayed auxiliary
  transfer and cemetery motion, not an original stable row.
* In the all-order construction the true overshoot is retained through
  its exact bounded readout psi_R(V_kappa). A finite unprojected
  vertical path from the unbounded true velocity to v_* is not asserted
  when sigma<=1; its expected length need not be finite.
* The added time-diagonal work E may be nonzero. Finiteness of its
  lift mass does not make the binary current tangent to a Hamiltonian
  level or remove the known straddling-pressure work.
* The physical tag is exactly I. Within one color a posterior-age
  entropy weight can vary, so EMD's general tag-difference term is
  not estimated by CBL11.
* Uniform mass as K or R increases and a source communication
  contradiction have not been established. The limited superunit
  potential comparison below does not supply such a mass bound.

## CBL8. Active threshold strips and a small superunit correction

On any threshold strip `|a|<=L_0<R`, the cemetery velocity v_*=3R is
above every threshold. Therefore its contribution to BOTH horizontal
components of CBL10 is exactly zero. On this strip the physical
horizontal current is the genuine individually killed binary current;
the cemetery population is used in the corrected chart potential and
in its explicitly paid death transfer, not as extra ordinary
horizontal occupation in this current. One may choose psi_R to be an
odd nondecreasing saturation. Then `1_(psi_R(u)<a)=1_(u<a)` for every
true receiving velocity u and every threshold in this strip.

There is a sharper interior bound for the correcting measure, pointed
out by `/root`. Do not count the artificial switch at the deterministic
terminal T as an INTERIOR drift atom: retain its terminal face, or
simply omit that switch. Likewise an immediate switch at zero belongs
to the initial face. For the positive interior correcting measure,

    beta_int((0,T))
       <=C T R^(1-sigma)+C R P(kappa<T)
       <=C_T [R/K+(T+1)R^(1-sigma)].                (CBL13)

The first inequality is CBL1 plus the bounded transfer only on genuine
early-death paths. The second uses FSG's original fidelity and velocity
exit bounds. Finite endpoint transfers remain in the physical faces;
they have not been set to zero.

For sigma>1, choosing R increasing to infinity and K/R increasing to
infinity makes this added time-Hessian measure tend to zero. Normalize
the correction by an affine function on an interior time interval;
its value and first derivative then also tend uniformly to zero there.

In the same regime the auxiliary hinge approaches the hinge of the
corresponding original un-stopped law. Indeed, if `p=P(kappa<T)`,

    E sup_(t<=T)|Y_t-X_t|
       <=3RT p+T E[1_(kappa<T) sup_(t<=T)|V_t|].

The stable maximal tail and sigma>1 make the last family uniformly
integrable; its restricted expectation tends to zero as p tends to
zero. Moreover `R p<=C_T[R/K+R^(1-sigma)]` tends to zero. Since a hinge
is 1-Lipschitz in its position argument, its auxiliary/original
difference consequently tends uniformly to zero. This uses only the
already paid superunit first moment and does not assert one when
sigma<=1.

These statements make the momentum correction and the physical
cemetery perturbation small for sigma>1. They do NOT make the binary
lift masses uniform in K: the opposite-color linear-tube constant can
still diverge as K increases. Nor do they remove the signed crossing
work, the EMD age-weight distinction, or the missing tangency step.

## Supporting arguments and provenance

* FSG, `trace_individual_fidelity_stops_cross_current.md`,
  `945d82144d96b02ee4b5684f609d5de56c9c48b5`; its complete independent
  audit is `entropy_audit_individual_fidelity_cross_current.md`,
  `3bfb653e5e1fa1712ead83331a09662370b0864f`.
* BPT, `../2026-11-01-window/carrier_packing_bellman_subquadratic_pair_trace.md`,
  `28148ced4a1c2442c0434694431d5f1527fc4dad`, supplies the positive
  original-pair tube bound used in CBL5.
* EMD, `../2026-11-02-window/current_entropy_threshold_minty_mass_debt.md`,
  `0aeedd662db594d75d37730eaaa9f16e66bfd946`, supplies the exact full
  Hessian product algebra, which was reread before CBL11.
* OMG, `entropy_original_current_minty_mass_gate.md`, distinguishes
  direct original-current pushes from synchronized observed pushes.
  CBL uses the latter throughout; no unpaid two-location test error
  is discarded.

The new element is the bounded cemetery velocity separated from all
active velocities, together with the explicit time-only convex
correction for its genuine finite momentum source. All further
source and geometric restrictions above remain part of the statement.
