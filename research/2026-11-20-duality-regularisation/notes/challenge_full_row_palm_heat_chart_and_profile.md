# The full-row Palm measure has an exact two-heat-parameter chart

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **FPC34**.
Status: exact frozen-full-row identities, including the genuine profile
derivative and normalized-branch subtraction. The remaining signed
profile allocation is not claimed to have a favorable sign.

Inputs: full GTC source **86fa7af3b306a4043b5df81885b1d35ffba045de**;
FRC34 **68700b114eb28019397005f0ab07a44b64f1de3d**; actual PMG
**28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**; and SIM34
**80564d4adbe4386d7a37b41e7e11a3b1c6f22c7a**. They were read
completely in this window. All Gaussian variances below are ACTUAL
variances, while the observer heat matrix convention is stated
separately in Section 4.

## 1. Hold the whole physical row fixed while changing variance

Fix one even measurable row lambda<=k(w)<=Lambda and one incoming
physical parent. Set a=sigma/2, P_q f=gamma_q*f, and

    m(theta)=P_theta k(0),
    B(theta)=a theta^a int_theta^infinity m(v)v^(-1-a)dv,
    B(theta)=(theta/Q)^a.

The canonical exogenous-clock change satisfies exactly

    Q^(-1-a)dQ=m(theta)theta^(-1-a)dtheta,
    dlog Q/dlog theta=m(theta)/B(theta).             (P1)

For a fraction s in (0,1), introduce the remaining and elapsed
PHYSICAL Gaussian variances

    q=theta(1-s),  ell=theta s,  theta=q+ell,
    xi=sqrt(theta) B_s.                             (P2)

Here B_s is PMG's normalized tilted Brownian coordinate, not its
physical posterior-mean velocity. Define

    h_q(xi)=P_q k(xi),
    phi_i,q(xi)=P_q[k(w)u_i(z+(0,w))](xi),
    U_i,q=phi_i,q/h_q,
    V_q(xi)=xi+q grad log h_q(xi),
    J_q(xi)=I+q Hess log h_q(xi).                    (P3)

The true arithmetic height U, the true posterior-mean physical
increment V, and its Jacobian J depend ONLY on (q,xi), not separately
on theta or ell. The physical receiving functions in phi are the
same ones as in the original native row. No state derivative of k
is taken. Positive q makes every expression smooth in xi.

The actual raw tilted Brownian density is

    gamma_ell(xi)h_q(xi)/m(theta).                  (P4)

This follows directly by multiplying the Brownian prefix density by
the conditional endpoint tilt. It is not a claim that the posterior-
mean coordinate V has this density; its Jacobian must be included
if changing from xi to V.

## 2. Exact cancellation of the clock normalization

Let nu_a(dQ)=c_a Q^(-1-a)dQ. For any nonnegative actual fraction
integrand, the Palm measure weighted by the PHYSICAL bracket factor
theta ds transforms as

    nu_a(dQ) theta ds
       [gamma_ell(xi)h_q(xi)/m(theta)]dxi
     =c_a(q+ell)^(-1-a)gamma_ell(xi)h_q(xi)
                                           dxi dell dq.       (P5)

The domain is q>0, ell>0. Both m(theta) and the normalization of the
endpoint law cancel exactly. This is the measure relevant to a
matrix action with coefficient theta J^2, after converting normalized
source gradients to physical xi gradients. It is not the unweighted
ds measure: omitting theta on the left would leave a factor
1/(q+ell) on the right.

In SIM's physical form the intrinsic current is

    D_(q,ell)=div J+J^(-1)grad logdet J
                          +(J-J^(-1))[grad log h_q-xi/ell].   (P6)

Indeed `b_normalized=sqrt(theta)grad log h_q` and
`B_s/s=sqrt(theta)xi/ell`; the outer sqrt(theta) in SIM combines
with ds into the theta ds measure of P5. Thus the apparent s=0
score singularity is exactly the ordinary incoming Gaussian score
xi/ell in this chart.

## 3. Gaussian and scale integration by parts, with their real signs

For a smooth compactly supported vector profile W(q,ell,xi),

    int gamma_ell h_q W.(xi/ell)dxi
        =int gamma_ell div_xi(h_q W)dxi.            (P7)

This removes the singular factor only by differentiating the WHOLE
profile, including its feature, output kernel and actual test. Applied
to P6 it recovers SIM's signed within-row cancellation; it is not an
absolute incoming-score bound.

A second identity exposes the theta derivative. Let f_q(xi) be
independent of theta (for example h_q F(U_i,q)), let Psi(theta,q,xi)
be a smooth scalar profile, and put

    R(ell)=int gamma_ell(xi)f_q(xi)
                                  Psi(q+ell,q,xi)dxi.

On any 0<ell_0<ell_1<infinity,

    (1/2)int_(ell_0)^(ell_1)(q+ell)^(-1-a)
           int gamma_ell Delta_xi[f_q Psi]dxi dell
      =[(q+ell)^(-1-a)R(ell)]_(ell_0)^(ell_1)
        +(1+a)int_(ell_0)^(ell_1)(q+ell)^(-2-a)R(ell)dell
        -int_(ell_0)^(ell_1)(q+ell)^(-1-a)
                   int gamma_ell f_q partial_theta Psi dxi dell. (P8)

Proof: differentiate the Gaussian convolution in ell and integrate
its derivative against (q+ell)^(-1-a). If the endpoints are integrable,
ell_0 decreases to zero and ell_1 increases to infinity, the lower
boundary is

    -q^(-1-a)f_q(0)Psi(q,q,0).                      (P9)

The bulk in P8 is positive for f_q Psi>=0, but P9 is a NEGATIVE
entrance trace and the profile derivative has no automatic sign.
Keeping only the positive bulk would change the identity.

The relevant inverse-power heat perspective also obeys

    (partial_q-(1/2)Delta_xi)[h_q U_i,q^(-p)]
       =-(1/2)p(p+1)h_q U_i,q^(-p)
                                      |grad log U_i,q|^2.     (P10)

Both h_q and phi_i,q solve the same heat equation, so P10 follows
by differentiating their homogeneous perspective. This is a genuine
height source on the frozen row. Combining P8 and P10 still requires
the full output/test profile; it does not create a source estimate
under a newly conditioned law.

## 4. The actual normalized-clock profile is not fixed in this chart

Fix a physical observation age r_phys and let D be its velocity-to-
forecast direction. At an original fraction the observer heat matrix is

    C_s=C+bQ(1-s)DD^T
        =C+bq [Q(theta)/theta]DD^T.                (P11)

The actual covariance is twice this matrix. A typical profile contains

    T_(Q(theta),1-q/theta)(y)
      K_(C+bq Q(theta)/theta DD^T)(y-z-DV_q(xi)).   (P12)

Although V_q is theta independent for the canonical FULL row, the
test and mirror in P12 are not. At fixed q,

    Q'=Q m/(theta B),
    partial_theta(1-q/theta)=q/theta^2,
    partial_theta(Q/theta)=(Q/theta^2)(m/B-1).      (P13)

Thus partial_theta Psi in P8 contains

    Q' partial_Q T +(q/theta^2)partial_s T,

as well as the exact Gaussian heat derivative with matrix
`bq partial_theta(Q/theta)DD^T`. These are derivatives of the TRUE
profile, with the entire full row frozen. Different parent rows have
different Q(theta), so this change of variables does not identify
their posterior tests. Compact regularized profiles justify P8
classically; in a rough profile limit the same derivative must be
retained distributionally with its boundary terms.

## 5. Exact normalized residual subtraction

The endpoint split used by FRC/SFC is

    k(w)gamma_theta(w)/m(theta)
       =c gamma_v0(w)+(1-c)R_(k,Q)(dw)/dw,
    v0=c_-Q(theta),     c_-=lambda^(1/a).           (P14)

Here 0<v0<=theta. Set beta(theta)=1/v0-1/theta and

    A_(theta,q)(xi)=P_q[gamma_v0/gamma_theta](xi)
      =(theta/v0)^(d/2)(1+q beta)^(-d/2)
                    exp[-beta|xi|^2/(2(1+q beta))],
    H_R(theta,q,xi)=h_q(xi)-c m(theta)A_(theta,q)(xi). (P15)

The half-floor extraction ensures H_R is strictly positive, with
structural bounds. The residual raw prefix density is

    gamma_ell(xi)H_R(theta,q,xi)/[(1-c)m(theta)].

Hence the residual Palm/bracket measure is exactly

    (1-c)nu_a(dQ)theta ds p_R(dxi)
      =c_a(q+ell)^(-1-a)gamma_ell(xi)H_R(theta,q,xi)
                                                   dxi dell dq. (P16)

The residual mean map and arithmetic height are

    V_R=xi+q grad log H_R,
    U_R,i={P_q(k u_i)-c m(theta)P_q[(gamma_v0/gamma_theta)u_i]}/H_R.
                                                               (P17)

They DO depend on theta at fixed q. In particular

    partial_theta H_R=-c[m' A+m partial_theta A],
    partial_theta V_R=q grad[(partial_theta H_R)/H_R]. (P18)

The exact derivative of the Gaussian term is

    partial_theta log A
       =d/(2theta)-(d/2)v0'/v0
         -(d/2)q beta'/(1+q beta)
         -(|xi|^2/2)beta'/(1+q beta)^2,
    beta'=-v0'/v0^2+1/theta^2,
    v0'=c_-Q'.                                     (P19)

If one keeps H_R inside f in P8, these extra theta derivatives must
be added to the last line. They cannot be omitted by citing the
canonical full-row theta independence of P3.

For orientation, the corresponding Gaussian branch can be filled
with the same reference-theta Brownian chart. Its raw density is
gamma_ell A and its posterior mean is

    V_G=[v0/(v0+q(1-v0/theta))]xi.

At the level of raw densities the two branch terms sum exactly to
gamma_ell h_q. Their height-weighted conditional means and velocity
means also recombine barycentrically. Their inverse-power features,
posterior-mean centres and optimal output tests are nonlinear, however,
so their operational entropies cannot be added and identified with the
canonical full-row operational entropy without a separate argument.

## 6. A useful reorganization and its exact missing constant mode

Splitting the PHYSICAL kernel first as
`k=lambda/2+(k-lambda/2)` would give a state-independent common stable
branch and a residual full row with the exact canonical structure P3.
That is a valid alternative law construction. It does not preserve
FRC's coercive scalar identity: without the normalized endpoint
Gaussian subtraction, the initial covariance trace is only
`2theta m'/m` and has no positive zeroth-order killing term.

For a row constant in w, k(w)=a_j, one has J_0=I at every variance
but theta/Q=a_j^(1/a), which may vary arbitrarily among incoming
parents. Thus a physical-kernel-first split cannot infer scalar
baseline control from J_0-I alone. The normalized extraction in
FRC was what made that otherwise invisible constant mode detectable.

The new usable facts here are the exact Palm chart P5/P16, the
canonical two-heat-parameter structure, and the explicit complete
profile terms P13/P18/P19. P8 exhibits a favorable bulk together
with its real adverse trace/profile terms. Paying that signed
combination on the actual common carrier remains the next step.
