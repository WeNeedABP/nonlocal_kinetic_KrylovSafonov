# A fixed Student collision numerator: the moment-reduced theorem and full-tail obstruction

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: exact auxiliary positive result and constant-row obstruction.
The physical transport cross term remains unpaid.

## FSCN1. Actual row and fixed observation

Let the actual kinetic law have an even predictable velocity jump
row K_s(w)dw, zero symmetric-truncation drift, and no continuous
velocity martingale. It need not be Markov. Fix Student-five scale R
once and for all, write `p=p5_R`, and assume the actual moment bound

    sup_(s,omega) integral |w|^2 Omega_R(w)K_s(w)dw = M_R < infinity,
    Omega_R(w)=C_d(1+|w|/R)^(d+5).                  (FSCN1)

The constant in Omega can be enlarged so that, uniformly in u and
`|theta|<=1`,

    Omega_R(w)^(-1)p(u)<=p(u-theta w)<=Omega_R(w)p(u).

Also assume the retained local lower floor
`K_s(w)>=lambda |w|^(-d-sigma)` for `|w|<=r_0`, with fixed r_0>0.
These are actual properties of the GMS bounded-physical-mark law.
They also hold for the stated bounded-Gaussian-variance clock law:
its large physical increments have all polynomial moments, and the
retained small-q part has a stable lower bound on a fixed small ball.
They do not hold for the original full stable tail.

Let f be the CURRENT p observation of the same actual law. Any fixed
common spatial blur may be included. At zero spatial blur, first
interpret the following inequalities as inequalities of measures in
x, rather than assuming a spatial density.

## FSCN2. Exact full admitted-mark Taylor matrix

Define the positive matrix receiving measure Q by its observed kernel

    Q_s(x,v)=E[delta_(X_s)(dx)
       integral K_s(w) w tensor w
          integral_(-1)^1 (1-|theta|)
                  p(v-V_s-theta w)dtheta dw].       (FSCN2)

With spatial blur replace delta_X by the same common positive
observation as in f. This definition keeps the actual row inside the
expectation. It does not replace a history-dependent coefficient by
a prescribed Markov row.

For any compact smooth velocity test,

    phi(v+w)+phi(v-w)-2phi(v)
      =integral_(-1)^1 (1-|theta|)
                       w tensor w : D^2 phi(v+theta w)dtheta.

Evenness and the factor one-half in the symmetric generator therefore
give the exact observed collision identity

    C_f=(1/2) sum_(i,j) partial_(v_i v_j) Q_ij.      (FSCN3)

All marks admitted by the one reduced actual law occur in Q. There is
no lag-dependent cutoff and no complementary large-mark debt in this
identity. The moment bound licenses all Taylor/Fubini steps. If a
source or population weight is present, its separate actual source
term is retained; it is not hidden inside FSCN3.

Moderation and the small-ball lower floor imply, as matrix measures,

    c_(R,r0,lambda,sigma,d) f I <= Q <= M_R f I.     (FSCN4)

For the lower bound use only `|w|<=r_0`, replace the translated p by
its uniform lower multiple of p, and integrate
`(e.w)^2 |w|^(-d-sigma)` over that ball. The angular integral is a
positive multiple of `r_0^(2-sigma)|e|^2`. For the upper bound use
`w tensor w<=|w|^2 I` and the moderation constant.

Consequently, for every gamma>=1 with finite H_gamma,

    integral ||Q||_F^2 f^(gamma-2)<=d M_R^2 H_gamma. (FSCN5)

A common positive Gaussian heat observation preserves FSCN4. For
`1<gamma<2`, the standard convex quadratic-over-power calculation
then dissipates the weighted gradient of Q/f. This is a FIXED
all-admitted-mark coefficient potential. It removes NSP's changing
cutoff issue only for this velocity collision numerator under FSCN1.

## FSCN3. Combining with the Student Stein numerator does not give ellipticity

Let `q=Q_R^Stein*mu`, where SFP gives
`Q_R^Stein=(R^2/3)p3_R`, `Z=-grad_v q`, and
`integral q^2 f^(gamma-2)<=C_d R^4 H_gamma`.
The exact observed physical equation is

    (partial_t+v.grad_x)f
      =(1/2)div_v div_v Q -sum_i partial_(x_i v_i)q+S_f. (FSCN6)

Its second-order matrix has blocks

    A_xx=0,       A_xv=A_vx^T=-(q/2)I,       A_vv=Q/2.

Since q>0 where f>0, this matrix is indefinite. To see this directly,
evaluate its quadratic form on `(x,v)=(t e,e)`: it equals
`-t q|e|^2+(1/2)e.Qe`, which is negative for large t. Hence bounded
positive Q/f and a quadratic Stein potential do not create a positive
kinetic diffusion matrix. A separate spatial/current argument is
still needed; no target spatial occupation theorem follows here.

## FSCN4. A low-frequency obstruction for the original full stable row

The near-entropy fixed-potential claim is false without the moment
reduction, already for a CONSTANT stable row and a point prior.
Take `f=p5_R` and let the collision multiplier be `-a|eta|^sigma`,
with a>0 and 0<sigma<2. Suppose some matrix field Q, even a signed
one, represented the exact collision by

    L_stable f=(1/2)div_v div_v Q

and had finite potential `integral ||Q||_F^2 f^(gamma-2)`.
For

    1<=gamma<1+5/(d+5),                             (FSCN7)

the density power `f^(2-gamma)` is integrable, since its tail exponent
is `(d+5)(2-gamma)>d`. Cauchy--Schwarz would imply

    integral ||Q||_F
       <=[integral ||Q||_F^2 f^(gamma-2)]^(1/2)
                                 [integral f^(2-gamma)]^(1/2)<infinity.

Its Fourier transform would then be bounded. The exact identity
would force

    (1/2) eta^T Qhat(eta) eta
                       =a |eta|^sigma fhat(eta).

The left side is O(|eta|^2), while `fhat(eta)->1` and sigma<2 make
the right side strictly larger in order at zero. This is impossible.
Thus no such exact second-order coefficient potential can be finite
in FSCN7, even before considering coefficient roughness or spatial
transport. The obstruction is at LOW frequency and reflects the
full stable row's infinite second moment.

At gamma=1 an equivalent positive-flux argument is especially short:
a finite quadratic-over-density potential would imply finite total
trace by Cauchy--Schwarz, whereas the positive all-mark Taylor flux
has total trace `integral |w|^2 nu(dw)=infinity`.

For comparison, if `d+sigma>2`, define the positive scalar flux by

    q(v)=[2a/Gamma(1-sigma/2)]
                 integral_0^infinity t^(-sigma/2)(g_t*p5)(v)dt,

where `ghat_t=exp(-t|eta|^2)`. Its Fourier multiplier is exactly
`2a|eta|^(sigma-2)fhat`, so `(1/2)Delta q=L_stable f`.
The integral converges at zero because sigma<2 and at infinity
because d+sigma>2. For large |v|=r, keep only `r^2<=t<=2r^2`
and a fixed positive amount of p5 mass near zero. This proves
`q(v)>=c r^(-(d+sigma-2))` directly. Its potential is already infinite
whenever

    gamma <= (d+14-2sigma)/(d+5).

This last stronger threshold concerns that particular positive flux;
the Fourier obstruction FSCN7 applies to every matrix representation.
Neither argument contradicts the fixed Stein numerator in SFP, whose
Fourier symbol and tail are entirely different from the stable
collision potential.


## FSCN5. The reduced collision payment retains gamma minus one

There is also a direct absolute-power estimate that does not require
writing the collision as a second-order numerator. Suppose the fixed
observation p has uniformly bounded relative velocity gradient and
Hessian, with shift moderation Omega, and the actual row obeys

    sup_(s,omega) integral |w|^2 Omega(w)^epsilon0 K_s(w)dw<infinity

for some epsilon0 in (0,1]. The fixed Student and Gamma-Gaussian
observations on the admitted moment-reduced laws satisfy this condition.
For `1<gamma<=1+epsilon0`, set epsilon=gamma-1. The observed density
inherits the same relative derivative and moderation bounds, so

    |D_v^2(f^epsilon)|<=C_R epsilon f^epsilon.

Symmetrize the genuine actual row and Taylor expand the backward
observed test `O^*(f^epsilon)`. At an intermediate jump point the
factor f^epsilon costs only `Omega(w)^epsilon`. Integrating against
the original law and using `O mu=f` yields

    |gamma integral f^(gamma-1) C_f|
                      <=C_R (gamma-1) integral f^gamma. (FSCN8)

Use positive regularization and fixed positive base blur before any
limits. The identity applies to the collision term only; true source
or killing terms remain separately present. This records a small
power factor that a crude pointwise bound `|C_f|<=C_R f` would lose.
It does not bound the signed spatial current.
