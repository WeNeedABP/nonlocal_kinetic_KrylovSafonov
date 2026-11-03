# Uniform H1 entropy compactness in a stretched short-slab chart

Date: 2026-11-03. Author: `/root/trace_geometry`.
Status: auxiliary refinement; independent audit requested.
Uniform Lipschitz regularity is NOT asserted for unbounded velocity.
The work-convergence conclusion below uses an explicit smooth interior
localization, including all of its signed boundary terms.

## HST1. Actual short-slab data and the harmless geometric extension

Use LMT's actual positive law, in RCC's original-row formulation. Write
`c=1/h>=1`, `I_h=[s_h,b_h]`, `b_h-s_h=ell/c`, and

    nu_h(t)=B_h(t,.) mu_t,
    B_h=D_h+kappa_h a_h >=1,
    kappa_h=exp[c(t-s_h)],
    Q_h=c kappa_h[beta_source,post^P-lambda_0 mu_t dt].  (HST1)

The source annulus and ell are fixed. LMT's actual source-by-source
future estimate gives, uniformly in h on the retained original horizon,

    mass(nu_h(t))<=M_*,
    integral v^2 nu_h(t,dx,dv)<=P_*,
    integral |x| nu_h(t,dx,dv)<=X_*.                    (HST2)

Only a first position moment is needed. The original generator K has
bounded jump size, and its squared-mark integral is bounded by a
constant q_2. The mass and momentum equations are conservative.

Extend nu_h by free streaming from its TRUE endpoint laws before s_h
and after b_h. This is an auxiliary extension used to form a global
convex resolvent. It changes neither the actual interior law nor its
endpoint data. It preserves mass, velocity second moment, and the two
conservative moment equations. The first position moment is bounded
on a common finite enlarged time interval. It may focus spatial atoms
outside the actual slab; no exterior whole graph or nonatomicity is
assumed.

Let H_h be the corresponding raw hinge. Its gradient is uniformly
bounded by the mass and first velocity moment. Define a positive time
measure, with a fixed h-sized buffer on each side,

    beta_h(dt)=c 1_(I_h^+)(t)dt,
    I_h^+=[s_h-h,b_h+h],
    F_h(t,x)=H_h(t,x)+integral (t-r)_+ beta_h(dr).        (HST3)

The added time-gradient is bounded by `ell+2`. Thus the common chart
images of compact physical regions and inverse preimages of compact
chart regions remain in fixed bounded boxes, uniformly in h.

For a compact smooth eta, the actual cumulative entropy source is zero
outside I_h under the free extension and is bounded inside by
`C_eta(1+c)`. Since c>=1, it obeys

    |G_eta,h(t,x)|<=C_eta beta_h(t).                    (HST4)

There is no artificial entropy atom at the extension endpoints: the
free extensions begin from the same actual endpoint phase laws. If a
different application has a genuine endpoint entropy atom, it must be
added explicitly and is not covered by this density estimate.

## HST2. Common smoothing and the exact source-square estimate

Convolve the FULL extended phase law, current, entropy/source fields,
and F_h with the same positive spatial Gaussian and compact positive
time kernel. Suppress both h and observation indices temporarily.
As in OCC/RCC,

    A_beta=[[1+P+beta,-j],[-j,1+rho]],
    J_beta=1+rho+P+pi+beta(1+rho),
    pi=rho P-j^2>=0.                                  (HST5)

The smoothed bound `|G_eta|<=C_eta beta` follows directly from HST4.
For the pulled-back compact entropy `c_eta=C_eta composed with G`,
the adjugate formula is

    partial_1 c_eta
       =[G_eta(1+rho)-j_eta-ell_eta]/J_beta,
    partial_2 c_eta
       =[G_eta j+rho_eta+I_eta+beta rho_eta]/J_beta.      (HST6)

The two compact entropy pair terms have the global unbounded-velocity
bounds RCC7. The single compact-entropy moments are bounded by
`|rho_eta|<=C_eta rho`, `|j_eta|<=C_eta rho`.
Therefore every term in HST6 except `G_eta j/J_beta` is uniformly
bounded, independently of h and the observation scale. In particular
the first source term uses `beta(1+rho)/J_beta<=1`.

The exceptional term has the following exact integrated bound. Smooth
change of variables and `j^2<=rho P` give, on any chart box K,

    integral_K |G_eta j/J_beta|^2 dy
      =integral_(G(K)) G_eta^2 j^2/J_beta dt dx
      <=C_eta integral beta P dt dx.                   (HST7)

The last inequality uses `J_beta>=beta rho`; points with beta rho=0
cause no problem because the numerator is then zero. Positive
convolution preserves `sup_t integral P(t,x)dx<=P_*` and
`integral beta(t)dt=ell+2`. Hence

    integral beta P dt dx <=P_*(ell+2),                 (HST8)

uniformly at every common observation scale. There is no factor c left
in this estimate.

Since also `|c_eta|<=M_*||eta||_infinity`, on every fixed chart box K,

    ||c_eta||_(W^(1,2)(K))+||c_eta||_infinity<=C_(eta,K). (HST9)

This estimate holds for the fixed-h observation limits and for any
diagonal sequence as h tends to zero. The compact entropy family has
strong L2_loc subsequences and weak W^(1,2)_loc subsequences. A
countable family of eta can be retained simultaneously.

## HST3. Why the same argument does not give a uniform Lipschitz bound

One cannot replace HST7 by a uniform pointwise bound. For example the
positive moment matrix with `rho=1`, `P=beta`, `j=sqrt(beta)` has pi=0.
If `|G_eta|` has the allowed size beta, then

    |G_eta j/J_beta| is of order sqrt(beta).

This is a test of the proposed matrix estimate, not a constructed
actual source law. It shows why the bounded-velocity argument from
OCC cannot be copied unchanged into the unbounded-velocity setting.
HST7 instead uses the actual uniformly finite velocity second moment.

## HST4. Uniform base bounds for the whole current and localized boundary

Use the ORIGINAL-row threshold current, retaining all marks of K:

    T_h=(rho_<a,j_<a,-W_a),
    W_a=integral L_K(a-v)_+ nu_h(dv),
    div T_h=Q_h(v<a)da.                                (HST10)

All assertions in this section concern its common observation and
base-only chart push before any asymmetric tag is inserted. On a
compact threshold strip, RCC11 plus the added beta term gives

    integral_(|a|<=L)|Hhat_a(y)|da<=C_L,

because the new term is bounded by `2L beta rho/J_beta<=2L`.
Evenness and bounded jump size also give

    integral_R W_a(t,x)da<=q_2 rho(t,x)/2.

After the chart push, the vertical variation projected to the base is
therefore bounded by `q_2 rho/(2J_beta)<=q_2/2`. Thus the ENTIRE current,
including its vertical component, has a uniformly bounded base
projection on compact threshold strips. This is stronger than just
the horizontal bound and is useful for products of Sobolev potentials.

To obtain the same bound for the boundary without inserting an
unpaid sharp time face, choose a smooth physical time cutoff chi_h
supported inside I_h, equal to one on a fixed relative interior
subslab, with `|chi_h'|<=C c`. Choose the common time-observation scale
smaller than a fixed fraction of the h-sized buffer in HST3. Then
beta=c at every observed time where this cutoff or its derivative
is nonzero.

AFTER the common observation and chart push, multiply by

    phi(y) chi_h(tau(y)) theta(a),                      (HST11)

where phi and theta are fixed smooth compact nonnegative chart and
threshold cutoffs. This keeps the exact symmetric current estimate.
Every new divergence term is explicitly retained:

    phi chi_h theta Qhat_<a,
    chi_h theta grad phi dot Hhat_a,
    phi theta chi_h'(tau) grad tau dot Hhat_a,
    phi chi_h theta' Zhat_a.                           (HST12)

For the physical source, original compensation and B_h>=1 give

    |Q_h| projected to (t,x) <=C c rho_nu,h(dt,dx)

on I_h. This remains true after the positive common observation.
On the localized chart region beta=c, so its pushed threshold source
density is bounded by `C c rho/J_beta<=C`. The same bound applies to
each separately marked positive and negative source contribution.

The time-cutoff term is bounded by the exact cancellation
`grad tau dot Hhat_a=rho_<a/J_beta` and hence by
`C c rho/J_beta<=C`. The fixed chart-cutoff and threshold-cutoff terms
use the whole-current base bound just proved. Consequently the
localized currents T_n and their FULL localized divergences obey

    projection_y |T_n| <=C_K dy,
    projection_y |div T_n| <=C_K dy                    (HST13)

on a common chart box and compact threshold strip. These constants
are uniform in h and in the sufficiently small common observations.
The threshold variable may still carry concentration. Birth marks
remain conditional marks; no density in all physical source variables
is asserted.

The current has not simply been stopped and its endpoints omitted.
The original sharp endpoint terms vanish for this compactly supported
time cutoff, and their replacement is the third, genuinely signed
term in HST12. If the actual sharp endpoints are retained instead,
their source/entropy traces must be carried separately; HST13 does not
assert a uniform base density for those endpoint measures.

## HST5. Whole-work convergence is paid after this localization

Fix eta and take a common diagonal subsequence. By HST9 and normal
compactness,

    c_n -> c strongly in L2_loc and weakly in W^(1,2)_loc,
    T_n -> T,       div T_n -> div T

weakly as finite measures on the retained compact set. Both bounds
in HST13 pass to the limit. In particular c, which is independent of
threshold, has an unambiguous almost-everywhere meaning against the
ENTIRE variation of T and its boundary.

The strong potential convergence and HST13 imply

    c_n T_n -> c T,
    c_n div T_n -> c div T                           (HST14)

weakly as measures. To verify this without assuming c is continuous,
first bound the contribution of c_n-c by its L1 base norm. Approximate
the fixed c by continuous functions in base L1, use HST13 uniformly,
and then apply weak convergence to each continuous approximation.

At positive scales the whole entropy work is

    W_n=grad_y c_n dot (T_n)_horizontal
                 =div(c_n T_n)-c_n div T_n.             (HST15)

Its total variation is uniformly bounded because the horizontal base
variation is bounded and `grad c_n` is bounded in L2. More precisely,
its base variation has an L2 bound on the compact chart box. By HST14
its distributional limit is `div(cT)-c div T`.

For the LIMIT current, mollify c in the base only. The functions and
gradients converge strongly in W^(1,2); HST13 pays their pairings with
the current and its boundary. The threshold derivative stays zero.
Passing the smooth product rule identifies the limit exactly:

    div(cT)=c div T+grad_y c dot T_horizontal,
    W_n -> grad_y c dot T_horizontal                 (HST16)

in distributions, and weakly along the selected subsequence as finite
measures. This passes the WHOLE work through a strong-potential
argument. It does not assert direct convergence of a product of two
weakly converging gradients/densities, or separate convergence of
every pressure and cumulative-source summand.

## HST6. Scope of the uniform compactness conclusion

The linear source and its marked cancellation terms have the uniform
boundary density required above. The conclusion applies to a countable
compact-entropy family in the smoothly localized LMT short slabs, and
to any further family with the same explicit moment/source bounds.
It is not asserted for the nonlinear receiving-log source merely from
its total O(c log c) mass, nor for an arbitrary physical history tag
inserted into only one observed current.

As h tends to zero, the inverse physical-time coordinate can collapse
on the short-slab chart. HST supplies no weak-Sard conclusion on that
critical set and no identification of marked current arcs with the
original source's future. It also does not identify a general Sobolev
potential value on an unpaid sharp endpoint face. The latter faces
remain a separate trace obligation whenever smooth interior
localization is not the desired statement.

Thus the new conclusion is uniform H1 compactness, uniform actual
linear-source/base bounds, and legal whole-work convergence under the
specified localization. The source-history/positive-subcurrent and
critical-time entropy gates, and the unrestricted target, remain open.

## Dependencies and provenance

- LMT `entropy_linear_age_martingale_tilt_chart.md`: actual law,
  exact signed phase source, uniform source-conditioned moments.
- RCC `root_raw_conservative_compact_entropy_lift.md`, audited at
  `eb9003f8eedcd66969e6aed7b2ac5f5315ce7c5a`: compact entropy affine
  pair bound and the no-cutoff threshold estimate RCC11.
- OCC/MBC/OIW: finite source time stretch, exact marked-boundary
  bookkeeping, and the remaining critical physical-time distinction.
- LVC's inherited source-by-source conditional-moment mechanism is
  acknowledged in LMT/RCC. HST uses its actual LMT application and the
  displayed determinant/source-square calculation, not a new path-law
  equivalence or a new general kinetic density theorem.
