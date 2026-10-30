# A point-started reference rectangle from Gaussian rotation

Date: 2026-10-30. Author: `/root/same_law_clock`.
Status: complete conditional-restart quadratic theorem for the constant-row
kinetic stable reference process. It does not restart an unrestricted
nonlinear law as if its increments were Gaussian.

This removes the Haar initial-position assumption from ABR
(`clock_actual_baseline_projected_rectangle.md`). It uses the actual
Gaussian phase law conditional on the common stable clock, and arbitrary
bounded coefficient labels independent of the terminal parameter.

## GPR1. Reference process, current covariance, and the desired quadratic form

Start the translation-invariant kinetic stable process at any deterministic
phase point `(x_0,v_0)`. Conditional on its fixed Poisson clock, every
velocity increment is Gaussian `N(0,q I_d)`, independently. A deterministic
restart time can be shifted to zero; condition on its phase point before
using the following calculation.

At a physical time s>0 define the strict-past clock moments

    P=sum_(r<s) q_r(s-r)^2,
    R=sum_(r<s) q_r(s-r),
    S=sum_(r<s) q_r.

Insert a current atom of size q and look at an interior operational point
with remaining length `a in (0,q)`. Its phase covariance is

    [[P,R],[R,S']] tensor I_d,
    S'=S+q-a.                                              (GPR1)

The matrix is positive definite almost surely for every s>0. Means are
irrelevant to the coefficient potential, so subtract them. Define

    D=S'-R^2/P,          E=P-R^2/S'.                        (GPR2)

Thus D is the conditional velocity variance given position, and E the
conditional position variance given velocity. For terminal physical lag h,

    W_h=Var(X+hV)=P+2Rh+S'h^2.

Let B be any scalar bounded label available at this interior point,
independent of the future terminal parameter h and of the future clock;
`|B|<=1`. It may depend on all the own history and the current bridge.
Replace B by its conditional mean given the current phase if necessary;
this only supplies a bounded function of the Gaussian phase vector.

Observe `X+hV` with an additional Gaussian of covariance

    theta h^2(a+R_h) I_d,
    R_h=sum_(r in (s,s+h])q_r(1-(r-s)/h)^2.

Let `V_theta(B)` be the squared posterior-label norm

    V_theta(B)=E |E[B | this observation]|^2.

The theorem is the uniform bound

    integral_0^T ds integral nu(dq) integral_0^q da
      integral_0^(T-s) dh
        E[(V_theta0(B)-V_theta1(B))/(a+R_h)] <= C T,         (GPR3)

for fixed `0<theta_0<theta_1`, with structural C. Labels may vary with
s,q,a and current history, but not with h. Matrix labels cost a finite
sum of such bounds. This is the exact quadratic coefficient-potential
loss from ABR21--22 for point-started smooth finite-shell perturbations.

## GPR2. A Gaussian conditional-expectation frame

Write the standardized Gaussian phase as two independent d-dimensional
standard Gaussian vectors U and Z:

    X=sqrt(P) U,
    V=(R/sqrt(P))U+sqrt(D) Z.

Then the noiseless terminal projection, divided by `sqrt(W_h)`, is

    cos(varphi(h)) U+sin(varphi(h)) Z,
    tan(varphi(h))=h sqrt(D)/(sqrt(P)(1+h R/P)).             (GPR4)

Because `P,R,S'>0`, the angle lies in `(0,pi/2)` and increases with h.
Its derivative is exactly

    varphi'(h)=sqrt(PD)/W_h.                               (GPR5)

After the extra Gaussian observation, its correlation with this noiseless
projection is

    rho_theta(h)=[1+theta h^2(a+R_h)/W_h]^(-1/2).           (GPR6)

Expand the bounded function B(U,Z) in orthogonal Gaussian Hermite chaoses
of degrees N=0,1,..., with coefficient tensors b_N. Use the standard
normalization for which

    sum_N ||b_N||^2=E B^2<=1.

Let `U_varphi:R^d -> R^(2d)` be the isometry
`z -> (cos(varphi)z,sin(varphi)z)`, and let
`R_(N,varphi)=(U_varphi^*)^(tensor N)` on symmetric degree-N tensors.
Gaussian conditional expectation gives the exact formula

    V_theta(B)=sum_N rho_theta(h)^(2N)
                                ||R_(N,varphi(h))b_N||^2. (GPR7)

For completeness, this follows first for products of normalized Hermite
polynomials by their generating function, and then by L2 density. A
degree-N chaos is contracted to the observed d-dimensional subspace and
multiplied by the N-th power of its Gaussian correlation. The degree-zero
term cancels from every amplitude difference.

The useful frame estimate is

    integral_J ||R_(N,varphi)b_N||^2 dvarphi
       <=C N^(-1/2)||b_N||^2,       N>=1,                  (GPR8)

for any subinterval J of `(0,pi/2)`. Indeed the Gram kernel of this
operator is

    R_(N,varphi)R_(N,psi)^*
       =cos(varphi-psi)^N I

on the observed symmetric tensors. Schur's bound applies because
`integral_(-pi/2)^(pi/2)|cos u|^N du<=C/sqrt(N)`.
This proof is dimension independent apart from the number of coefficient
components; it is not a one-dimensional velocity assumption.

## GPR3. Terminal-lag averaging on one dyadic interval

Fix a dyadic terminal band `h in [H,2H]`. Positivity of P,R,S' gives

    W_H<=W_h<=4W_H.

GPR5, GPR8, and the pointwise contraction bound imply

    integral_H^(2H)||R_(N,varphi(h))b_N||^2 dh
       <=C min(H, W_H/(sqrt(PD)sqrt(N)))||b_N||^2.         (GPR9)

The future clock functional R_h is increasing in h: each old atom's
weight increases and new nonnegative atoms are added. The mean-value
bound in theta therefore gives

    [rho_theta0(h)^(2N)-rho_theta1(h)^(2N)]/(a+R_h)
       <=C (N H^2/W_H)
          [1+c H^2(a+R_H)/W_H]^(-N-1).                    (GPR10)

Put `z=H^2(a+R_H)/W_H`. The elementary bounds

    sup_(N>=1) N(1+c z)^(-N-1)<=C/z,
    sup_(N>=1) sqrt(N)(1+c z)^(-N-1)<=C/sqrt(z)

hold for every z>0. Apply them separately to the two bounds in GPR9,
then sum `||b_N||^2<=1`. The result is

    integral_H^(2H)
        [V_theta0(B)-V_theta1(B)]/(a+R_h) dh
      <=C H min(1/(a+R_H),
                 sqrt(W_H)/(sqrt(PD)sqrt(a+R_H))).         (GPR11)

This estimate is nonnegative and retains the fixed coefficient label.
It uses rotation of the observed Gaussian subspace, not a fictitious
monotonicity of the changing spatial projection.

## GPR4. Two past clock windows pay the inverse covariance factors

Let A and B_0 be the total clock sizes in the past physical intervals
`[0,s/4]` and `[3s/4,s]`, and set `M=min(A,B_0)`.
They are independent positive stable variables, each with time length
s/4. All negative moments of M exist and obey

    E M^(-z)<=C_z s^(-z/alpha),       z>0.                 (GPR12)

Here no positive clock moment is used. The conditional variances in
GPR2 have the deterministic lower bounds

    D>=M/4,
    E>=s^2 M/16.                                         (GPR13)

For D before the current bridge, use the least-squares representation

    S-R^2/P=min_c sum_(r<s)q_r[1-c(s-r)]^2.

If `|c|<=2/s`, every late-window term has absolute bracket at least
1/2. If `|c|>2/s`, every early-window term has absolute bracket at least
1/2. This proves the first bound. For E before the bridge, use

    P-R^2/S=min_c sum_(r<s)q_r[(s-r)-c]^2.

The two window ranges of s-r are separated by at least s/2. For every
c, one whole window has distance at least s/4, proving the second
bound. Adding the current bridge variance q-a increases BOTH D and E.

Also

    W_H/(PD)
       =1/D+2H R/(PD)+H^2/E
       <=(D^(-1/2)+H E^(-1/2))^2.

The inequality follows from `R^2<=PS'`. Consequently

    sqrt(W_H)/(sqrt(PD))
       <=C(1+H/s)M^(-1/2).                               (GPR14)

This avoids an erroneous estimate using positive moments of the entire
stable clock, which could be infinite at the required powers.

## GPR5. Summing the current clock size and the bridge position

The change in integration order

    integral nu(dq) integral_0^q f(a)da
       =(c/alpha)integral_0^infinity a^(-alpha)f(a)da       (GPR15)

is exact. Combine GPR11 and GPR14, and put

    D_*=M/[C^2(1+H/s)^2].

Up to a structural factor, the current-clock integral is bounded by

    H E I_alpha(R_H,D_*),
    I_alpha(R,D)=integral_0^infinity a^(-alpha)
           min((a+R)^(-1),D^(-1/2)(a+R)^(-1/2))da.         (GPR16)

The mass-only bound is `I_alpha(R,D)<=C R^(-alpha)`. It yields a
uniform constant after expectation, since
`E R_H^(-alpha)=C/H`. The improvement at small H/s is as follows.

If `alpha>1/2`, use the second term in the minimum and the convergent
beta integral:

    I_alpha(R,D)<=C D^(-1/2)R^(1/2-alpha).

Independence of the past and future clocks, GPR12, and the negative
moment formula for R_H give

    H E I_alpha(R_H,D_*)
       <=C(1+H/s)(H/s)^(1/(2alpha)).                       (GPR17)

If `alpha<1/2`, split a at D. The small-a part is at most
`D^(-1/2) integral_0^D a^(-alpha-1/2)da`, and the large-a part is at
most `integral_D^infinity a^(-alpha-1)da`. Thus

    I_alpha(R,D)<=C D^(-alpha),
    H E I_alpha(R_H,D_*)
       <=C (H/s)(1+H/s)^(2alpha).                         (GPR18)

At `alpha=1/2`, the same split gives

    I_(1/2)(R,D)<=C D^(-1/2)[1+log_+(D/R)].

For `H<=s`, stable scaling and GPR12 show

    H E I_(1/2)(R_H,D_*)
       <=C (H/s)[1+log(s/H)].                             (GPR19)

To check the logarithmic expectation explicitly, write
`M=s^2 M_1`, `R_H=H^2 R_1`. Then
`log_+(D_*/R_H)` is bounded by a constant plus `2log(s/H)`,
`log_+ M_1`, and `log_+(1/R_1)`. The latter has finite expectation by
any negative moment of R_1; `M_1^(-1/2)log_+ M_1` is bounded at infinity
and zero below one. Independence pays the product term.

All three bounds are combined with the mass-only constant when H>=s.
Thus a dyadic terminal band has the bound

    C min(1,(H/s))                         if sigma<1,
    C (H/s)[1+log(s/H)] for H<=s, C otherwise, if sigma=1,
    C min(1,(H/s)^(1/sigma))                if sigma>1,    (GPR20)

after adjusting constants. In the first and third lines the powers of
`1+H/s` from GPR17--18 are harmless on H<=s; the constant bound is used
on the complement.

## GPR6. Fine terminal lag, initial physical time, and restart scope

At a fixed s>0, sum GPR20 over dyadic bands H below T. The bands with
H<=s have a uniformly bounded geometric sum, including the critical
logarithm. The number of larger bands is at most
`C[1+log_+(T/s)]`. Therefore the full terminal-lag/current-clock integral
at s is bounded by that quantity. Finally,

    integral_0^T [1+log(T/s)]ds=2T.

This proves GPR3 and pays both the zero terminal-lag edge and the initial
physical-time edge. Every clock size was included in GPR15; there is no
separate discarded large-clock or no-clock-event branch.

The argument is invariant under deterministic phase translation and
kinetic Galilean shift. It therefore applies after a conditional restart
of the CONSTANT-ROW reference process from an arbitrary phase point,
with a bound independent of that point. The initial point need not be
averaged against Haar measure. It also gives the actual point-started
quadratic coefficient-loss bound for smooth finite-shell perturbations,
with the same interpretation and nonlinear remainder qualification as
ABR7.

This is not a theorem that arbitrary actual post-restart laws are
Gaussian. Their clock-conditioned phase laws need not have the Gaussian
conditional-expectation frame in GPR7, and the correlated-prior example
GNI shows that global endpoint concentration cannot replace it. A
nonlinear estimate must either control that change of phase law in the
projected potential or retain an additional signed physical-current
identity. The present theorem supplies a fully paid reference estimate
and an exact positive mechanism—rotation across terminal lags—that a
successful nonlinear argument would need to preserve.
