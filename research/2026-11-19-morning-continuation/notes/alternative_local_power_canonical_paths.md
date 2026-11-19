# Local canonical paths for small-power coefficient dissipation

Date: 2026-11-19 UTC. Author: `/root/alternative`.
Identifier: **CPE32**, version 1.
Status: written analytic auxiliary theorem, independent audit requested.
No physical coefficient-label alignment or occupation estimate is claimed.

## 1. Statement on one fixed observed field

Let n>=d>=1, 0<sigma<2, and let J:R^d->R^n be a linear isometry.
Let 1<p<=3/2. Write z(y)=(f(y),q(y)), with f>0 and q=fB.
Assume B(y) lies in a fixed convex set K of vectors (or matrices with
the Frobenius norm) such that every B in K satisfies

    0<b_0<=|B|<=b_1<infinity.                          (CPE1)

Examples are a scalar interval [lambda,Lambda], or symmetric matrices
whose eigenvalues lie in that interval. Convexity is used below to
retain the lower norm along the density-weighted interpolated B.

Define the convex coefficient potential and symmetric Bregman form

    F_p(f,q)=|q|^2 f^(p-2)=f^p |B|^2,
    D_p(z,z')=<grad F_p(z')-grad F_p(z),z'-z>.         (CPE2)

For a fixed ell>0 suppose that the SAME denominator has the translation
ratio bound

    R^(-1) f(y)<=f(y+u)<=R f(y)
             for every y and |u|<=ell,       R>=1.    (CPE3)

All energy integrals below are nonnegative extended integrals. Then

    int_R^n int_(|w|<=ell) D_p(z(y),z(y+Jw))
                           |w|^(-d-sigma) dw dy
      <=C R^7 int_R^n int_(|u|<=ell)
                 D_p(z(y),z(y+u)) |u|^(-n-sigma)du dy. (CPE4)

The constant depends only on n,d,sigma,b_0,b_1 and is UNIFORM as
p decreases to one. If M_p=int f^p<infinity, the full directional
energy satisfies

    E_J<=C R^7 E_full+C ell^(-sigma) M_p.             (CPE5)

The second term is the complete, explicitly retained large-mark tail.
The full-angular energy is not a measure domination of the directional
Levy measure; it arises by averaging two-step paths in the output.

## 2. The Hessian and a ratio-local triangle inequality

Along a variation df=f a, dq=f(B a+b), direct differentiation gives

    D^2 F_p[(df,dq)]^2
      =f^p [p(p-1)|B|^2 a^2
                  +4(p-1)a B.b+2|b|^2].             (CPE6)

In the two coordinates `sqrt(p-1)|B|a` and the component of b along B,
the matrix is

    [ p, 2sqrt(p-1); 2sqrt(p-1), 2 ].

Its determinant is 2(2-p)>=1 and trace is p+2<=7/2.
Its eigenvalues therefore lie between 2/7 and 7/2. Components of b
perpendicular to B have coefficient 2. Consequently the bracket in
CPE6 is uniformly comparable to

    (p-1)|B|^2 a^2+|b|^2.                             (CPE7)

This calculation retains the small density-direction factor p-1;
it does not divide that direction by a spurious uniform eigenvalue.

For two endpoints z_j=(f_j,f_j B_j), the straight segment satisfies

    f_s=(1-s)f_0+s f_1,
    B_s=[(1-s)f_0 B_0+s f_1 B_1]/f_s,
    partial_s B_s=(f_0 f_1/f_s^2)(B_1-B_0).           (CPE8)

The B_s remain in K. Integrating CPE6 on the segment gives D_p.
For any pair in a triple of states whose masses all lie in [r,Rr],
the elementary bounds on f_s, f_0 f_1 and 1<p<=3/2 imply

    c R^(-3) A_(jk)<=D_p(z_j,z_k)<=C R^4 A_(jk),
    A_(jk)=r^(p-2)(p-1)|f_j-f_k|^2
                              +r^p|B_j-B_k|^2.       (CPE9)

For example the B term before bounding is a constant multiple of
`f_s^(p-4) f_j^2 f_k^2 |B_j-B_k|^2`; its lower and upper bounds
are respectively `R^(-3)r^p` and `R^4 r^p` times that square.
The density term is bounded similarly using exponent p-2 in [-1,-1/2].
The constants in CPE9 include only b_0,b_1.

The ordinary squared triangle inequality for each component of A yields

    D_p(z_0,z_2)<=C R^7
                         [D_p(z_0,z_1)+D_p(z_1,z_2)]. (CPE10)

This is a RATIO-LOCAL triangle inequality. It is not a p-uniform global
triangle inequality for arbitrary densities.

## 3. Averaging an intermediate phase point

Fix a nonzero w with |w|<=ell and average u over

    U_w=B_(|w|/8)(Jw/2) subset R^n.

Every pair among y, y+u and y+Jw is at distance at most ell.
Therefore CPE3 puts their three masses in [r,Rr] for a common r,
and CPE10 gives

    D_p(z(y),z(y+Jw))
      <= C R^7 |w|^(-n) int_(U_w)
          [D_p(z(y),z(y+u))
                    +D_p(z(y+u),z(y+Jw))]du.        (CPE11)

After integration in y, the second term is the same integral as the
first under u->Jw-u, since that reflection preserves U_w. Now multiply
by |w|^(-d-sigma) and integrate w. On U_w,

    3|w|/8<=|u|<=5|w|/8.

For a fixed u the eligible w therefore lie in an annulus of radii
comparable to |u|, and their d-dimensional volume is at most C|u|^d.
Thus

    int 1_(u in U_w) |w|^(-d-sigma-n) dw
                               <=C|u|^(-n-sigma).    (CPE12)

All integrands are nonnegative, so Tonelli is legitimate even before
finiteness is known. Since |u|<=5ell/8, this proves CPE4 with the stated
full-angular cutoff ell.

## 4. The actual large marks and a polynomial ratio class

For B,B' in K, expansion of CPE2 and Young's inequality give

    0<=D_p(z,z')<=C_(b_1)(f^p+(f')^p),               (CPE13)

uniformly for 1<p<=3/2. In particular the mixed terms
`f (f')^(p-1)` and `f' f^(p-1)` are bounded by the endpoint powers.
Translation invariance of dy and the exact finite tail integral
`int_(|w|>ell)|w|^(-d-sigma)dw=C ell^(-sigma)` prove CPE5.

Suppose, more strongly, the ratio hypothesis is available for every ell
with R(ell)<=C_0(1+ell)^N. Then

    E_J<=C(1+ell)^(7N) E_full+C ell^(-sigma)M_p.       (CPE14)

For 0<epsilon<=1, choose ell=epsilon^(-1/(7N+sigma)). It follows that

    epsilon E_J<=C epsilon^theta E_full
                               +C epsilon^(1+theta)M_p,
    theta=sigma/(7N+sigma)>0.                        (CPE15)

This is a conditional absorption tool WHEN the physical signed estimate
already has a small factor epsilon multiplying this SAME fixed-field
directional energy. Neither that prefactor nor a logarithmic-age
telescope is supplied by CPE15. In particular a nonzero multiple of
M_p/h is not integrable at h=0 merely because its coefficient is small.

## 5. Verification of the ratio premise for an elliptic stable observer

The only standard kernel input here is the isotropic stable density
bound at time one

    c(1+|y|)^(-n-sigma)<=k(y)<=C(1+|y|)^(-n-sigma).    (CPE16)

It implies `k(y+u)<=C_0(1+|u|)^(n+sigma) k(y)` by the triangle
inequality, and the reverse ratio follows by replacing u by -u.
Convolution with ANY nonzero finite positive measure mu preserves both
inequalities. Thus f=mu*k satisfies CPE3 with
`R(ell)=C_0(1+ell)^(n+sigma)`. No physical density of mu is assumed.
If q=(B_0 mu)*k for a bounded coefficient label B_0 in the convex K,
then q/f also lies in K pointwise.

CPE16 was checked in the primary author-hosted paper Chen--Zhang,
*Heat kernels for time-dependent non-symmetric stable-like operators*,
arXiv:1709.04614v1, Section 1, displayed isotropic estimate immediately
before Theorem 1.1:
https://sites.math.washington.edu/~zchen/nonsymmetricHK-arXiv.pdf .
Only that ordinary constant-coefficient stable density estimate is
used. The paper's regularity assumptions on state-dependent rows are
not asserted for the repository's physical kernel.

The ellipsoidal observer ESA32 reduces to this case by its exact linear
coordinate change. One must transform the physical embedding J and its
mark normalization as well. For the natural kinetic plane
`D_h w=(-h w,w)`, the map `diag(h I,I)^(-1)D_h w=(-w,w)` has length
sqrt(2)|w|; the remaining stable scale contributes its explicit
power-law mark-rate factor. No rate factor disappears in this change.

## 6. Two remaining native interfaces

1. If the physical kernel coefficient depends on the physical mark w,
   each q_w is a DIFFERENT frozen latent-coefficient numerator. CPE4
   applies to one fixed q_w, but integrating such inequalities over
   infinitely many marks does not identify the derivative of one
   finite coefficient potential. The exact mark-diagonal problem in
   the earlier CRP note remains unless an additional construction
   supplies a common finite potential or a lawful summation weight.
2. The full-angular observer has extra spatial jump directions and,
   for ESA32's repaired horizon ordering, a changed scale amplitude.
   Its physical transport and scale derivatives, native source,
   four rectangle faces or the corresponding characteristic faces,
   literal exits and full receiving tails must be retained together.

Thus CPE32 is a new analytic comparison for an explicitly fixed
observed field. It does not contradict the archived phase-singular
actual laws and does not establish spatial overlap, the PES/CRV
history sign, or the exact unrestricted Holder target.

## Read repository sources

- `../../2026-11-01-window/direct_nonlocal_absolute_power_small_channel.md`:
  NSP1--9 and the two stated unresolved complement/cutoff interfaces.
- `../../2026-11-08-endpoint-communication/notes/coefficient_risk_potential_and_mark_diagonal.md`:
  CRP2--4, especially the distinction between a frozen coefficient
  label and the physical SAME-mark coefficient.
- `alternative_ellipsoidal_stable_observer_order.md` (ESA32):
  exact changed-observer ordering and its declared physical-current gap.

The Hessian polynomial in CPE6 and determinant were additionally checked
symbolically with SymPy; the displayed algebra and path argument are
the proof. This diagnostic is not formal verification.
