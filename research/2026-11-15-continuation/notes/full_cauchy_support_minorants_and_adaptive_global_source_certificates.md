# Full Cauchy support minorants and adaptive global source certificates

Date: 2026-11-15 UTC. Authors: `/root` and `/root/lag_flux` independently
identified the support-minorant certificate; `/root` supplies this proof
and the discrete Fejer norm bound; the lag worker owns implementation.
Abbreviation: **SCM**, version 1 (mathematical interface).
Status: exact certificate construction. Independent review and the
implementation binding are pending. No counterexample is asserted.

IRC gives the pointwise best source of an explicit smooth profile over
the entire even ellipticity class. Its global derivative remainder is
safe but can lose the cancellation seen in a candidate. SCM preserves
that cancellation on each phase box by fixing a supporting linear
functional of the absolute mark integral. The resulting two branches
are smooth finite expressions. Their upper bounds certify a global
source even when the refinement budget is exhausted.

## 1. Exact profile and full-class source

Use the exact FRC/IRC normalization d=sigma=1, nu_0(dw)=dw/(pi w^2),
velocity period 2R with R>2, spatial period L, and normalized ellipticity
lambda_0,Lambda_0. The physical target constants are lambda_0/pi and
Lambda_0/pi. Set c=(lambda_0+Lambda_0)/2, d_0=(Lambda_0-lambda_0)/2.
The displayed real finite Fourier/Bernstein field is

    f(t,x,v)=sum_j B_j^D(t)
                 sum_(k,m) a_(j,k,m) exp(2pi i k x/L+i pi m v/R).

Its coefficients have exact conjugate symmetry. The function is smooth
and globally bounded on the target D, independently of the measurable
coefficient chosen below. Write u=x/L and use (t,u,v) coordinates on

    C_all=[0,1] times [0,1] times [-1,1].

Let P_z(theta) be IRC's real finite cosine polynomial, so

    D_w f=-2 sin^2(theta/2) P_z(theta),
    L_0 f=-(1/R)int_0^pi P_z(theta)dtheta,
    A[f](z)=(1/R)int_0^pi |P_z(theta)|dtheta.

These are the COMPLETE periodized physical Cauchy integrals. There is
no small-mark exclusion or receiving-tail cutoff. The exact attainable
minimum source is

    H_*(z)=(|B(z)|-d_0 A[f](z))_+,
    B=f_t+(v/L)f_u-c L_0 f.                         (SCM1)

IRC's single measurable row q_*(z,w)=c+d_0 xi(z)sign(D_w f(z)), with
the stated clipped xi, realizes |h_*|=H_* everywhere. All certification
below concerns this one explicit classical f and this admissible row.

## 2. An arbitrary bounded mark sign gives a global minorant

Fix a finite partition 0=a_0<...<a_B=R and numbers s_b in [-1,1].
Define s(theta)=s_b on theta in [pi a_(b-1)/R,pi a_b/R]. Extend it
evenly and periodically to physical marks. Let L_b be the exact full
Cauchy operator of that wrapped band, as in FRC. Define

    ell_s[f](z)=(1/R)int_0^pi s(theta)P_z(theta)dtheta
               =-sum_b s_b L_b f(z).              (SCM2)

For EVERY phase z, including phases unrelated to the choice of s,

    A[f](z)>=ell_s[f](z).                          (SCM3)

This follows pointwise from sP<=|P|. It has no approximation premise
and remains true when ell_s is negative. Therefore

    H_*(z)<=max(0,Psi_+(z),Psi_-(z)),
    Psi_epsilon=epsilon B-d_0 ell_s[f],
    epsilon in {+1,-1}.                            (SCM4)

The two branches can equivalently be written

    Psi_+=Tf-sum_b(c-d_0 s_b)L_b f,
    Psi_-=-Tf+sum_b(c+d_0 s_b)L_b f.                (SCM5)

Both endpoint coefficients lie in the original fixed ellipticity
interval. The same sign support must occur in both branches; freezing
only the clipped scalar xi of a previous field would be a different,
more restrictive construction.

Every L_b has the exact finite multiplier S_b(m) from FRC. Thus ell_s
is a finite Fourier/Bernstein profile with multiplier

    beta_s(m)=-sum_b s_b S_b(m).

Its exact coefficients can be enclosed by FRC's directed integer
interval arithmetic. Coefficient uncertainty enlarges the certified
branch bounds; it does not replace the underlying exact band operator.

### A useful sign choice at a box center

At the exact center z_C of a phase box, subdivide theta in [0,pi].
Use the proved interval range of P_(z_C) on each cell. Assign s=+1
on a certified nonnegative cell, s=-1 on a certified nonpositive cell,
and s=0 on an unresolved cell. The first and last cells include the
physical small-mark and folded endpoint regions. No cell is deleted.

The support at the center approaches A[f](z_C) as sign ambiguity is
resolved. Its shortfall is bounded by the complete integral of |P|
on the unresolved cells. No lower-bound claim for that shortfall is
needed: even a wholly unresolved sign support still satisfies SCM3.
Multiple roots, an identically zero polynomial, and failure to meet
a desired mark tolerance all yield wider valid bounds.

The sign partition can differ between phase boxes. This does not
change the already defined global selector q_* in SCM1; each support
is only a valid upper-bound witness for its box.

## 3. Taylor bounds retain the local equation cancellation

For one fixed support, write its branch as

    Psi_epsilon=b_0+v b_1,
    b_0=epsilon f_t-epsilon c L_0 f-d_0 ell_s[f],
    b_1=(epsilon/L)f_u.                            (SCM6)

Here b_0 and b_1 are finite Fourier/Bernstein profiles in normalized
coordinates. In particular all spatial derivatives below are with
respect to u, with the physical factor 1/L already in b_1.

For a multi-index beta=(beta_t,beta_u,beta_v), the exact derivative is

    D^beta Psi=D^beta b_0+v D^beta b_1
                   +beta_v D^(beta-e_v)b_1.        (SCM7)

The last term is zero when beta_v=0. Omitting it would incorrectly
differentiate the true kinetic transport. Let N(g) denote the maximum,
over its Bernstein levels, of the Fourier coefficient l1 norm. For
any box C inside C_all, a valid derivative bound is

    K_beta=N(D^beta b_0)+max_(v in C)|v| N(D^beta b_1)
                      +beta_v N(D^(beta-e_v)b_1).   (SCM8)

The actual finite coefficient cancellation in b_0 is performed before
N is applied. Restricting its Bernstein time polynomial to the box by
exact de Casteljau subdivision can improve K_beta but is optional.
The global bound is already valid. Directed interval coefficients and
norm bounds must be rounded outward throughout.

Let z_C be the center and r=(r_t,r_u,r_v) its half-widths. For any
integer p>=0, the straight-line multivariable Taylor formula yields

    sup_C Psi <= upper(Psi(z_C))
       +sum_(1<=|alpha|<=p)
           upper(|D^alpha Psi(z_C)|) r^alpha/alpha!
       +sum_(|beta|=p+1) K_beta r^beta/beta!.        (SCM9)

For clarity, the last coefficient follows by expanding the (p+1)-st
directional derivative along z_C+s(z-z_C) and integrating its Taylor
remainder: the multinomial factor cancels the (p+1)! denominator.
All boxes are convex, so the entire intervening segment stays in C.
The zeroth term retains its SIGN. A strictly negative branch margin
can therefore pay the derivative terms on a whole box.

Apply SCM9 separately to both supports in SCM4, using the SAME s.
The maximum of their upper bounds and zero is a proved upper bound
U_C for the exact minimal source on C. The proof does not presume
smoothness of H_* or of the optimal row's moving mark boundaries;
only the two fixed-support branch functions are differentiated.

## 4. Complete adaptive partition and stopping certificate

Start from any finite rectangular partition of C_all. Give each leaf
its full sign partition and branch bound U_C. A refinement replaces
one leaf by children whose union is exactly that leaf, with boundary
faces retained. Recompute signs and branch bounds on the children.
One may also replace a child's new bound by its minimum with the
parent's valid bound, which preserves validity and monotonicity.

At every finite stage, regardless of the choice of leaves to split,

    ||h_*||_(L_infinity(Q)) <= max_(all current leaves) U_C.    (SCM10)

The periodic x extension makes one complete normalized phase period
an upper-bound cover of the target x chart. This upper bound itself
requires only L>0. If source LOWER bounds are also taken from every
phase center, impose L<=2 as in corrected IRC v2; then each phase
has an interior target representative, or a boundary limit when L=2.
The continuous H_* makes those pointwise lower bounds legitimate for
the essential supremum. The equation-time endpoint t=0 and velocity
endpoints |v|=1 are likewise harmless upper-bound faces and limiting
lower-bound values when applicable.

A stop at maximum depth, maximum leaves, or an operation budget must
report the CURRENT COMPLETE leaf maximum. It is still a certificate,
possibly a wide one. A requested tolerance is not a proved tolerance
unless the actual upper/lower enclosure or target-upper test passes.
Unresolved leaves and mark cells are counted rather than omitted.

For review, preserve the exact input, its hash, the implementation
hash, arithmetic precision, stop reason, partition, sign supports,
two branch bounds and their Taylor/remainder contributions. A later
refinement is a new enclosure of the same exact profile, not a new
solution or a semigroup approximation.

## 5. A sharper exact norm bound from sampled Bernstein controls

The following elementary reproducing-kernel estimate avoids a
derivative remainder and gives a rational sampling constant.

Let p(theta) be any trigonometric polynomial of degree at most n,
sampled on N>2n equispaced nodes, with arbitrary common origin. For
n=0 its supremum equals any sample magnitude. For n>=1 set M=N-n
and let

    F_j(theta)=(1/j)|sum_(a=0)^(j-1) exp(i a theta)|^2,
    V(theta)=[M F_M(theta)-n F_n(theta)]/(M-n).      (SCM11)

F_j is nonnegative, has average one, and Fourier coefficients
(1-|k|/j)_+. Thus V has Fourier coefficient one for every |k|<=n.
Its degree is M-1. Discrete convolution reproduces p EXACTLY:

    p(theta)=(1/N)sum_(ell=0)^(N-1)
                         p(theta_ell)V(theta-theta_ell).       (SCM12)

Indeed the largest possible difference of a frequency of p and V
is n+(M-1)=N-1, so no nonzero multiple of N can alias. Each discrete
sum of F_M or F_n is exactly N, because its nonconstant frequencies
have magnitude less than N. Positivity therefore gives

    (1/N)sum_ell |V(theta-theta_ell)|
          <=(M+n)/(M-n)=N/(N-2n).

Consequently

    ||p||_infinity <= [N/(N-2n)] max_ell |p(theta_ell)|.        (SCM13)

For a two-variable trigonometric polynomial of degrees K,M_v, use
the tensor product of these reproducing kernels. On N_u>2K and
N_v>2M_v equispaced phase grids,

    ||p||_infinity <= C_grid max_grid |p|,
    C_grid=[N_u/(N_u-2K)] [N_v/(N_v-2M_v)],          (SCM14)

with a factor one in a zero-degree coordinate. The double absolute
kernel sum factors into the two one-dimensional sums. This proof is
valid for real or complex coefficients and does not use floating DFT.

Finally apply SCM14 to EVERY time Bernstein control polynomial f_j.
Since B_j^D(t)>=0 and sum_j B_j^D(t)=1 on [0,1],

    ||f||_(L_infinity(D))
        <= C_grid max_(j,phase grid) upper(|f_j|).  (SCM15)

Exact rational C_grid and directed evaluations make this a rigorous
global norm bound. Taking its minimum with FRC's coefficient l1
bound or a known positive-interpolation range preserves validity.
There is no time-sampling remainder and no unproved assertion that
the global maximum lies on a grid.

## 6. What a resulting certificate does and does not establish

Together with exact interior values from FRC, SCM supplies a true
solution bound M, full-class source bound H, oscillation lower bound
Delta and actual Euclidean separation delta. It therefore certifies
Delta/(M+H) for one explicit bounded classical solution and one
admissible measurable full-tail kernel.

The target is refuted only by a fixed-tuple sequence for which
Delta/[(M+H)delta^alpha] is unbounded for EVERY alpha>0. A small
finite source, an increase in optimized grid separation, or leaving
HHC's coefficient class does not imply that quantifier. OSM and TCG
also exclude single-spatial-mode and bounded temporal/velocity
complexity searches in their exact stated scopes.

Exact foundational bindings:

- FRC v1: `lag_full_cauchy_band_symbols_and_explicit_classical_residual_certificates.md`,
  `6508ef887a26c8968c6ba816abef4df6be1ad61a`; backend
  `f82b53607d2d8549cc31904563852b8c3db4ddef`.
- IRC v2: `lag_inverse_residual_selector_for_the_full_class_and_its_threshold_kernel.md`,
  `6698f95d5c35eca629ea0759ba9c3b10654b0d02`; independent audit
  `541f023c1604bcb741a43f04cf457d7fc79f6b18`.
- The floating search's DC support inequality is the discrete positive-
  quadrature counterpart of SCM3. Its independent audit is
  `../audits/lag_audit_multimode_inverse_search_v2.md`,
  `d73ab2a27989f8f36bb393b5ecfc8bf317e4652f`. It is NOT used as a
  continuum source certificate.

Implementation and independent mathematical/code review are pending
and will be appended without changing these exact target obligations.
