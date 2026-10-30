# Compact moment matrices, determinant heat balance, and temperature faces

Date: 2026-10-30. Author: `/root/matrix_pressure_trace`.
Status: exact pointwise and observed-moment identities; independent audit
requested. The final order of spatial-observation and velocity-scale
limits remains open. No unrestricted Holder conclusion is asserted.

This develops PMR's positive matrix reaction with a COMPACT velocity
test. It is a weighted observable of the unchanged actual law, not a
killed law. The distinction removes the hard-killing reaction found in
`geometry_bounded_pressure_flux_and_killing_obstruction.md`.

## CMR1. A compact matrix test with a two-sided positive gain

Fix a radial smooth function chi with `0<=chi<=1`, `chi=1` on B1 and
`chi=0` outside B2. Let `D=d+1`, and define

    psi(v)=chi(v)(1,v) in R^D,
    Q(v)=psi(v)psi(v)^T,
    w(v)=(1+|v|)^(-d-sigma).

For every admissible frozen increment-even row k, there are constants
`c,C,C0>0`, independent of that row, such that

    c w(v) I_D <= B_k(v):=L_k Q(v)+C0 Q(v)
                                     <= C w(v) I_D.        (CMR1)

All constants may depend on the fixed cutoff chi and on the structural
parameters. Q is compactly supported, and all its first two derivatives
are bounded.

Here is a proof of both inequalities. For a vector `b=(b0,bv)`, put
`g=b.psi`. On `v in B3`, retain in the carré du champ the receiver sets
`y in B1` and `y in B5\B4`. The stable lower kernel bound on their
bounded distances from v gives

    Gamma g(v)
       >=c[ integral_B1 (b0+bv.y-g(v))^2 dy+|g(v)|^2 ]
       >=c' |b|^2.                                      (CMR2)

The last step follows from symmetry of B1 and
`(b0-g(v))^2+g(v)^2>=b0^2/2`. The possible kernel singularity only
improves this lower bound; the carré du champ itself is finite by the
smoothness of g and sigma<2. The centered small/large jump split gives
`|L_k g|<=C|b|`. Consequently `|L_k g|^2<=C Gamma g` on B3, and

    L_k(g^2)=Gamma g+2g L_k g
       >=(1/2)Gamma g-C0 g^2.

Thus the lower inequality in CMR1 holds on B3. The upper inequality
there follows from the uniform boundedness of LQ and Q and the positive
lower bound for w on B3.

Outside B3 one has `Q(v)=0`, and

    L_k Q(v)=integral_B2 Q(y) k(y-v)|y-v|^(-d-sigma)dy.

Distances are comparable to `1+|v|`. The fixed Gram matrix
`integral_B2 Q(y)dy` is positive definite because chi=1 on B1.
This proves both remaining bounds in CMR1. In particular B_k is a
positive matrix-valued gain at every departure velocity.

Also `tr Q<=C_chi w` globally. The scalar gain weight is strictly
positive everywhere, whereas Q is allowed to vanish outside B2.

## CMR2. Rescaling, fixed centers, and exact bounded relative flux

For a fixed velocity center a and radius r>0 set

    z=(v-a)/r,       Q_(r,a)(v)=Q(z).

For an actual kinetic occupation mu with its own predictable row,
define the base matrix and relative current measures

    M_(r,a)=integral Q(z)mu(dv),
    J_(r,a),i=integral z_i Q(z)mu(dv),
    b_(r,a)=integral w(z)mu(dv).

Let A_(r,a) be the integral of the rescaled positive gain B_k, including
the factor r^(-sigma). The actual moment equation is

    (partial_t+a.grad_x)M_(r,a)+r sum_i partial_(x_i)J_(r,a),i
       =A_(r,a)-C0 r^(-sigma) M_(r,a),                    (CMR3)

and

    c r^(-sigma)b_(r,a) I_D <= A_(r,a)
                              <=C r^(-sigma)b_(r,a) I_D. (CMR4)

All original physical-time traces are retained. Additional positive
birth terms of an already justified actual population can be retained
on the favorable right side. This note does not change an arbitrary
population's conditional row or invent a common recent-cohort row.

Since Q is supported in `|z|<=2`, for every vector h in R^d,

    -2|h| M <= sum_i h_i J_i <= 2|h| M.                    (CMR5)

A stronger quadratic form is useful. Whenever M>0,

    sum_i J_i M^(-1) J_i <=4M.                            (CMR6)

Indeed, the positive block moment matrix with blocks
`M,J_i,integral z_i^2 Q mu` gives
`J_i M^(-1)J_i<=integral z_i^2 Q mu` by its Schur complement.
Sum in i and use `|z|^2<=4` on Q's support. This proof is preserved
under common base observation. These are relative bounds, unlike an
absolute bound on the entries of the flux.

The center a must stay fixed in this calculation. Substituting a
base-dependent conditional mean would create additional derivatives.

## CMR3. The concave determinant root and its exact Hessian metric

For a positive definite D-by-D matrix M write

    f(M)=(det M)^(1/D),
    B_M(H,K)=-D^2 f(M)[H,K]
      =(f(M)/D)[ tr(M^(-1)H M^(-1)K)
                  -tr(M^(-1)H)tr(M^(-1)K)/D ].             (CMR7)

B_M is positive semidefinite on symmetric matrices, and
`D f(M):M=f(M)`. CMR6 therefore gives

    sum_i B_M(J_i,J_i)<=4 f(M).                            (CMR8)

The trace-product terms subtracted in CMR7 are nonnegative when H=K;
the remaining sum is bounded by taking the trace of CMR6 against
M^(-1). This gives a dimension-independent constant four in CMR8.

Let G_epsilon be spatial Gaussian observation of covariance
`2 epsilon I_d`; physical time and the velocity center remain exact.
Use subscripts epsilon for the observed moment matrices and gains.
Set, at one center and one physical time,

    E(t,epsilon)=integral_R^d f(M_epsilon(t,x))dx,
    P(t,epsilon)=integral_R^d b_epsilon(t,x)
                          [D f(M_epsilon(t,x)):I_D]dx.

The identities below are first on positive-definite observed matrices,
with the usual localization in physical time. Singular matrix limits
are not differentiated directly. A positive matrix regularization must
retain its actual equation and errors if needed.

The exact auxiliary heat identity is

    partial_epsilon E
       =integral sum_i B_(M_epsilon)
                   (partial_i M_epsilon,partial_i M_epsilon) >=0.
                                                               (CMR9)

It follows locally from
`(partial_epsilon-Delta_x)f(M_epsilon)
 =sum_i B_(M_epsilon)(partial_i M_epsilon,partial_i M_epsilon)`.
Global passage uses `0<=f(M)<=tr M/D` and spatial cutoffs in the
distributional Laplacian: the cutoff error is bounded by its Laplacian
supremum times the finite trace mass. Thus no bound on a velocity tail
or on an entropy gradient at spatial infinity is inserted.

For the physical equation the exact entropy current is

    a_i f(M_epsilon)+r D f(M_epsilon):J_epsilon,i.

Its relative part has absolute value at most `2r f(M_epsilon)` by
CMR5. Physical spatial infinity is therefore paid by the finite trace
mass for every fixed center. The current Hessian term is
`-r sum_i B_(M_epsilon)(partial_i M_epsilon,J_epsilon,i)`.
Cauchy--Schwarz in the Hessian metric and CMR8 give the precise bound

    c r^(-sigma) P
       <=partial_t E+C0 r^(-sigma)E
                         +2r sqrt(E partial_epsilon E).   (CMR10)

The physical-time endpoint terms are essential. The useful feature is
that E itself is bounded by a trace mass; there is no inverse-pressure
initial entropy in CMR10.

## CMR4. Integration over all velocity centers

For a finite physical-time interval I=[t0,T], set

    Ecal_r(epsilon)=r^(-d) integral_da integral_I E_(r,a)(t,epsilon)dt,
    Pcal_r(epsilon)=r^(-d) integral_da integral_I P_(r,a)(t,epsilon)dt.

Define Ecal's fixed-time version by omitting the time integral.
Fubini and the compact support of Q give the exact trace identity

    r^(-d) integral_da tr M_(r,a)(t,dx)
        =[integral tr Q(z)dz] m_t(dx),                     (CMR11)

where m_t is the unweighted base law. Likewise
`r^(-d) integral_da b_(r,a)=(integral w) m_t`; w is integrable since
sigma>0. Thus all these center-integrated scalar masses are finite and
uniform in r. If the actual population mass is at most B, then

    Ecal_r(epsilon)<=C_chi B |I|,
    Ecal_r at each endpoint <=C_chi B.                     (CMR12)

One can first remove physical spatial cutoffs at each fixed a, and then
integrate a. This avoids imposing a first velocity moment merely to
integrate the harmless free current `a f(M)` over all centers.

Integrating CMR10 and using Cauchy--Schwarz in `(a,t)` gives

    c Pcal_r(epsilon)
       <=r^sigma [Ecal_r(T,epsilon)-Ecal_r(t0,epsilon)]
           +C0 Ecal_r(epsilon)
           +2 r^(1+sigma)
                    sqrt(Ecal_r(epsilon) partial_epsilon Ecal_r(epsilon)).
                                                               (CMR13)

In particular the debit after multiplying by r^sigma is EXACTLY
`r^(1+sigma)`, not r or r^sigma. Integrating over a heat interval
`0<epsilon<e0` and retaining the monotone zero-heat limit gives

    integral_0^e0 Pcal_r(epsilon)depsilon
       <=C B (r^sigma+|I|)e0
          +C r^(1+sigma) sqrt(e0 Ecal_r(e0)
                                  [Ecal_r(e0)-Ecal_r(0)]). (CMR14)

One may replace the bracket by the mass bound, but keeping it shows the
actual heat entropy increment. This estimate is compatible with a
source that diverges at zero heat scale at a locally integrable rate.

## CMR5. A bounded temperature and its favorable fine face

Let `m=tr M`, eta>=0, and form

    M_eta=M+eta m I_D,
    J_eta,i=J_i+eta tr(J_i) I_D,
    A_eta=A+eta tr(A) I_D.                                (CMR15)

These satisfy the SAME equation CMR3 with M,J,A replaced by their
eta versions. The positive gain satisfies

    A_eta >=c r^(-sigma)b(1+D eta) I_D.                    (CMR16)

Moreover CMR6 still holds for M_eta,J_eta: their underlying positive
matrix integrand is `Q+eta tr(Q)I_D`, still supported in `|z|<=2`.
Since `tr Q<=C_chi w`, one has `b>=c_chi m`, and hence

    D f(M_eta):A_eta
       >=c1 r^(-sigma)(1+D eta) partial_eta f(M_eta).      (CMR17)

The scalar trace equation used in this identity is part of the actual
matrix equation; it has not been replaced by a conservative equation.

Define Ecal_r(epsilon,eta) using f(M_eta) in CMR4. The heat identity
and flux estimate remain valid. Integrating the physical-time equation
therefore gives

    c1(1+D eta) partial_eta Ecal_r
       <=r^sigma Bcal_r(epsilon,eta)+C0 Ecal_r
          +2r^(1+sigma)sqrt(Ecal_r partial_epsilon Ecal_r),
                                                               (CMR18)

where Bcal is the exact final-minus-initial entropy. Its endpoints are
bounded by `C_chi B(1+D eta)`. Integrating over `eta_-<eta<eta_+`
yields the full temperature rectangle

    c1[(1+D eta)Ecal_r]_(eta_-)^(eta_+)
       <=r^sigma integral_(eta_-)^(eta_+) Bcal_r deta
         +(C0+c1 D) integral_(eta_-)^(eta_+) Ecal_r deta
         +2r^(1+sigma) integral_(eta_-)^(eta_+)
                    sqrt(Ecal_r partial_epsilon Ecal_r)deta. (CMR19)

The lower eta face has the favorable sign when (CMR19) is rearranged
as a lower bound on `(1+D eta_-)Ecal_r(eta_-)`. All physical-time
endpoints, the upper temperature face, the scalar loss, and the actual
heat debit remain visible. A covariance/temperature fine face alone does
not remove the separate spatial heat face.

## CMR6. Rank detection and the unresolved double limit

At a base point where the actual conditional velocity is confined to
an affine hyperplane `n.v=b0`, every nonzero M_(r,a) has kernel vector

    ((n.a-b0)/r,n).

Thus the singular-base hyperplane theorem makes its polar matrix rank
deficient. Integrating over a does NOT preserve this rank condition;
the determinant must be evaluated before center integration.

For fixed r, the source functional Pcal_r diverges as epsilon decreases
to zero if the base singular component has positive mass. To identify
this implication precisely, take the scalar reference b_(r,a), and put
`A=M_(r,a)/b_(r,a)` as a matrix density. It is bounded by CMR1's weight
comparison. On a positive part of the singular base and on a positive
set of centers, A is nonzero and rank deficient. The continuous
positive-definite functional

    F(A)=(det A)^(1/D) tr(A^(-1))/D

tends to infinity as a bounded matrix approaches a nonzero singular
matrix: if lambda_max>=delta>0 and lambda_min tends to zero, then
`F(A)>=D^(-1)(lambda_max/lambda_min)^(1/D)`.

Ratios of common Gaussian observations are posterior conditional
expectations of this bounded matrix density. As the observation noise
vanishes they converge in probability to A under the corresponding
lifted reference law; approximation of A by bounded continuous matrix
functions proves this without a reference density. Apply bounded
continuous lower truncations of F and then Fatou. The joint retained
parameters are physical time and velocity center. This proves the
stated divergence, with nonzero matrix mass supplied by CMR11.

CMR13--14 do not contradict that divergence. They allow an integrable
fine-heat concentration, and the prefactor r^(1+sigma) only disappears
when the velocity scale is removed while a positive heat scale remains.
The rank statement instead requires removal of base observation at
fixed r. CMR19 exposes a favorable temperature face but does not yet
exchange these limits. A proof must either pay that heat debit uniformly
through the ordered corner, or extract an additional all-scale
coercivity/entropy telescope. Fixed-rate receiving-jump examples retain
singular no-jump mass, so the fixed-r positive reaction alone cannot
supply the missing step.
