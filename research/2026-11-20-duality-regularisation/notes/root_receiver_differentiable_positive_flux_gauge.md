# A receiver-differentiable positive matrix-potential gauge

Date: 20 November 2026. Author: `/root`.
Identifier: **RFD34**.
Status: explicit positive-flux reconstruction and new quantitative
receiver-derivative estimates, submitted for independent review.
No derivative of the measurable physical source row is assumed.
The fractional-mass kinetic transport mismatch remains.

## 1. Prior result and the actual additional question

The complete prior source
`research/2026-10-30-second-window/clock_exact_positive_matrix_potential.md`,
exact **acee395e411e60a62718f520ee30ed6fba4bf6bd**, was read. Its PMP5
ALREADY gives a uniformly positive full Riesz matrix potential when
`d+sigma>2`, and a finite-variance version in every dimension/order.
It uses the SDK dilation gauge. Its first divergence retains a radial
integral of the merely measurable angular row multiplier.

The current PMG construction, exact
**28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**, and the full-row chart
FPC34 **d05b22bd34f2d9a132ad34081ee10e68aa004e40** provide a different
explicit gauge. The independent FPK derivation is
**f871b3e9fd1011d03dd496fe453e90452a2ca0a8**. The positive-factorization
range is inherited, not new. This note investigates the RECEIVER
regularity of this particular gauge, which PMP does not assert.

Write `sigma=2a`, `0<a<1`, and assume `d+2a>2`. Let gamma_q be
the Gaussian of actual covariance qI. Fix one complete even row

    k(w)=k(-w),       0<lambda<=k(w)<=Lambda.

The normalization c_(d,a)>0 is chosen so that

    c_(d,a) int_0^infinity theta^(-1-a)gamma_theta(w)dtheta
                                                =|w|^(-d-2a).

All constants below depend only on d,a,lambda,Lambda. Smoothness is
only in the receiving displacement w. The source (t,x,v_0), and hence
its choice of k, may be arbitrary and measurable.

## 2. Explicit PMG potential and its unchanged operator identity

Define

    h_q(xi)=P_q k(xi),
    V_q(xi)=xi+q grad log h_q(xi),
    J_q(xi)=DV_q(xi)=I+q D^2 log h_q(xi),
    xi_q(v)=V_q^(-1)(v),
    R_a(q,xi)=int_0^infinity (q+ell)^(-1-a)
                                             gamma_ell(xi)dell. (RFD1)

The tilted endpoint conditional law has density proportional to
`k(w)gamma_q(w-xi)`. Its covariance divided by q equals J_q. Comparing
that law to the reference Gaussian gives

    (lambda/Lambda)I<=J_q<= (Lambda/lambda)I.        (RFD2)

For the lower bound use
`Var_pi(e.W)=inf_c E_pi(e.W-c)^2`; for the upper bound test the
reference mean. Thus V_q is a global smooth strongly monotone
diffeomorphism. Evenness gives V_q(0)=0 and
`c|v|<=|xi_q(v)|<=C|v|`.

Set

    B_q(v)=h_q(xi_q(v)) J_q(xi_q(v))^2
                                      /det J_q(xi_q(v)),
    N_k(v)=c_(d,a) int_0^infinity
                          R_a(q,xi_q(v)) B_q(v)dq. (RFD3)

This is a symmetric positive matrix, even in v. Gaussian rescaling
shows `R_a(q,c v)` and `R_a(q,v)` are uniformly comparable for c in
any fixed compact positive interval. Also

    int_0^infinity R_a(q,v)dq
        =(1/a)int_0^infinity ell^(-a)gamma_ell(v)dell
        =C_(d,a)|v|^(2-d-2a).                     (RFD4)

The last integral is finite at infinity exactly when d+2a>2.
Consequently

    c_*|v|^(2-d-2a)I<=N_k(v)
                          <=C_*|v|^(2-d-2a)I, v!=0. (RFD5)

For every phi in C_c^2(R^d), the original even-compensated operator
has the exact representation

    L_k phi(0)=(1/2)int N_k(v):D^2 phi(v)dv.       (RFD6)

For completeness, take the genuine PMG martingale for the endpoint
law `k(w)gamma_theta(w)/m(theta)`, where m=P_theta k(0). In physical
elapsed variance ell its bracket is J_q^2 dell, q=theta-ell, and
its current raw density is `gamma_ell h_q/m(theta)`. Itô's formula
for phi, multiplied by `c_(d,a)m(theta)theta^(-1-a)dtheta`, gives
RFD6 after changing to (q,ell) and then pushing xi through V_q.
Absolute Fubini is justified by the positive majorant RFD5 against
the compact Hessian. The singularity at zero is locally integrable
because 2a<2. The original endpoint side uses even compensation at
zero and its actual bounded-test tails. This is an alternative proof
of PMP's operator factorization, with a different matrix gauge.

## 3. Uniform derivative bounds for the fixed-q maps

Gaussian differentiation and h_q in [lambda,Lambda] imply, for each
fixed integer j>=1,

    |D^j h_q|<=C_j q^(-j/2),
    |D^j log h_q|<=C_j q^(-j/2).

Combining these with RFD2 and differentiating the inverse map gives

    |D_v xi_q|<=C,
    |D_v^2 xi_q|<=C q^(-1/2),
    |D_v^j B_q|<=C_j q^(-j/2), j=0,1,2.           (RFD7)

The j=0 bound includes a uniform positive lower matrix bound for B_q.
These are ordinary derivatives of heat averages of the entire frozen
row; they never differentiate k itself.

Let `F_q(v)=R_a(q,xi_q(v))B_q(v)`. The chain rule yields

    |D F_q|<=C[|D R_a|(q,xi_q(v))
                              +q^(-1/2)R_a(q,xi_q(v))],
    |D^2 F_q|<=C[|D^2 R_a|+q^(-1/2)|D R_a|
                                      +q^(-1)R_a](q,xi_q(v)). (RFD8)

Second derivatives in RFD8 are used only for q>0 and v!=0, before
integration. Their all-q absolute integral need not be finite.

## 4. Elementary resolvent-kernel estimates

Put r=|v|. The following estimates hold on any annulus comparable
to r, and also with v replaced by xi_q(v), by RFD2.

For `0<q<=r^2` and j=0,1,2,

    |D^j R_a(q,v)|<=C r^(-d-2a-j).                (RFD9)

To check this, differentiate gamma_ell, bound each derivative by a
finite Gaussian moment times `ell^(-j/2)gamma_(C ell)`, use
`(q+ell)^(-1-a)<=ell^(-1-a)`, and rescale ell by r^2.

For `q>=r^2`,

    R_a(q,v)<=C q^(-1-a) r^(2-d),                 d>2,
    R_a(q,v)<=C q^(-1-a)[1+log(q/r^2)],            d=2,
    R_a(q,v)<=C q^(-a-1/2),                       d=1, (RFD10)

and, in every dimension,

    |D R_a(q,v)|<=C q^(-1-a)r^(1-d),
    |D^2 R_a(q,v)|<=C q^(-1-a)r^(-d).             (RFD11)

For RFD10 split the ell integral at r^2 and q. In dimensions d>2
the Gaussian Green integral is bounded by C r^(2-d); d=2 gives its
logarithm, while d=1 is bounded by C q^(1/2) before the factor
q^(-1-a). For RFD11 use explicit Gaussian derivatives: the first
has factor r/ell, the second has factors 1/ell and r^2/ell^2.
The ell integrals with these factors are bounded respectively by
C r^(1-d) and C r^(-d). This also proves the stated upper bounds
in d=1, without asserting a finite undifferentiated Green integral.

It follows from RFD8--11, by elementary q integration, that

    int_0^infinity |D F_q(v)|dq<=C r^(1-d-2a),
    int_(r^2)^infinity |D^2 F_q(v)|dq
                                        <=C r^(-d-2a),
    |D^2 F_q(v)|<=C r^(-d-2a)q^(-1), 0<q<=r^2. (RFD12)

For example the small-q first derivative is bounded by
`C r^(-d-2a)(r^(-1)+q^(-1/2))`, which is integrable. In the d=2
large-q terms, the logarithm is integrable against every displayed
power q^(-1-a) or stronger. The d=1 potential itself requires a>1/2
as already stated, while these derivative integrals require only a>0.

## 5. Receiver C1 and logarithmic modulus of its gradient

The local domination in RFD12 permits differentiation of RFD3 once
on every compact set away from zero. Therefore

    N_k is C^1 on R^d\{0},
    |D N_k(v)|<=C |v|^(1-d-sigma).                 (RFD13)

There is also the uniform annular modulus

    |D N_k(v+h)-D N_k(v)|
      <=C |h| |v|^(-d-sigma)
                         [1+log(|v|/|h|)],
    0<|h|<=|v|/4.                                 (RFD14)

Indeed split q at |h|^2 and |v|^2. Below |h|^2 use the sum of the
two first-derivative bounds in RFD12; its integral is at most
`C |h| |v|^(-d-sigma)`. Between those two scales apply the mean
value theorem along v+th and the small-q Hessian bound. The resulting
integral is `C |h| |v|^(-d-sigma)log(|v|/|h|)`. Above |v|^2 use
the integrated Hessian bound on the same comparable annulus. This
proves RFD14, including continuity of the derivative uniformly over
all measurable rows in the ellipticity class.

In particular N_k is locally C^(1,gamma) away from zero for every
gamma<1, with structural bounds on annuli after scaling. No bounded
pointwise second derivative is claimed. The small-q q^(-1) estimate
is precisely why such a stronger claim does not follow here.

## 6. Exact receiver current and original-law interpretation

Let `b_k=div_v N_k`, with `(div N)_i=sum_j partial_j N_ij`.
It is an odd continuous vector field off zero and

    |b_k(v)|<=C |v|^(1-d-sigma).                   (RFD15)

Integrating RFD6 once by parts gives

    L_k phi(0)=-(1/2)PV int b_k(v).grad phi(v)dv.  (RFD16)

For sigma>=1 the PV is equivalently interpreted by subtracting
grad phi(0) inside a fixed unit ball. The remaining small-v integrand
is absolutely integrable. In the integration by parts, the constant
gradient part of the small-sphere boundary cancels by evenness of N;
the remaining boundary is O(r^(2-sigma)) and tends to zero.
There is no boundary at infinity for a compactly supported gradient.

For sigma<1 the current kernel is locally integrable. For an actual
nonnegative kinetic population mu, retaining its source row k_z,
define at each (t,x)

    J(t,x,v)=(1/2)int b_(k_z)(v-v_0)mu(t,x,dv_0).

This is a receiving-velocity density, possibly still a measure in x.
The original adjoint equation has the exact form

    (partial_t+v.grad_x)mu=div_v J+retained source. (RFD17)

For every receiving velocity ball B_R, uniformly over its centre,

    int_(B_R) |J(t,x,v)|dv
                              <=C R^(1-sigma)mu(t,x,R^d). (RFD18)

This follows by integrating the Riesz majorant in RFD15; no velocity
moment or phase density of mu is required. An ordinary first-order
ray-flux representation already exists for this low-order regime;
RFD18 is not claimed as a new regularity theorem. The additional
feature here is the smooth receiving gauge and its explicit modulus.

For a jointly measurable family of source rows, h, J and the inverse
map are jointly measurable (the inverse is the unique solution of a
continuous uniformly monotone equation). Thus all these kernels can
be selected on the original source law. No row resampling, receiver
symmetry or source derivative is introduced.

The positive matrix flux is still comparable to `I_(2-sigma) mu`,
whereas the kinetic time/transport term acts on mu. RFD13--18 do not
replace that mass, bound a general adjoint phase density, or absorb
the kinetic commutator. They provide a quantitative receiver-side
regularisation of the exact positive flux for subsequent duality work.

Pre-review correction: the current in RFD17 is PLUS one half the
matrix divergence, so its distributional divergence agrees with the
adjoint operator. The initial draft's opposite sign in the definition
of J was corrected; no estimates change. Exact initial bytes
3ea84e99bb34612af5c1c0ea6d17f156fe38d7c3 are retained under versions.
