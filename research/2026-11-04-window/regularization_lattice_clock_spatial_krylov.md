# A spatial Krylov estimate for arbitrary predictable even lattice clocks

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: LCK. Status: complete auxiliary candidate; independent
audit requested. This is a one-dimensional finite-activity theorem.
It is not asserted for the target's infinite small-mark component.

The new step is an ordinary-time two-flight calculation. It upgrades
the inherited mesoscopic Gaussian estimate to an UNBLURRED projected
spacetime occupation estimate for this particular clock model.

Frozen quantitative input: BMK,
`../2026-11-03-evening/comm_bounded_jump_mesoscopic_krylov.md`,
`d9479933fac674a83de5cc395096947959744770`, together with its audit
`cfb7f7f2e9a1251c8dfc5b17c09856e1f5ee73b1`.
BMK1--4 reconstruct CGL/EGR; their mesoscopic theorem is an inherited
input, not reproved or claimed as new here.

## LCK1. Actual model and conclusion

Let 0<epsilon<=1. On 0<=t<=1 let V be an actual martingale whose only
jumps are +epsilon and -epsilon, with predictable compensator

    [a_t/(2epsilon^2)](delta_(epsilon)+delta_(-epsilon))dt,
    0<lambda<=a_t<=Lambda.                               (LCK1)

There is no continuous velocity martingale part and no drift. The rate
may depend on the entire past and on an initial tag. Let X'=V exactly.
For simplicity take a deterministic starting phase (x_0,v_0); a Galilean
change reduces it to (0,0) without changing spacetime Lebesgue measure.
The constants below are independent of that starting phase and epsilon.
Mixtures with uniformly bounded initial velocity second moments also
satisfy the corresponding statement.

The projected occupation

    mu_epsilon(E)=E int_0^1 1_E(t,X_t)dt

has a decomposition into positive measures

    mu_epsilon=eta_epsilon+r_epsilon(t,x)dt dx,
    ||eta_epsilon||<=2epsilon^2/lambda,
    ||r_epsilon||_(L^q((0,1)xR))<=C,                     (LCK2)

for some q=q(lambda,Lambda)>1. In particular every nonnegative Borel g
satisfies

    E int_0^1 g(t,X_t)dt
       <=C ||g||_(L^(q'))+(2epsilon^2/lambda)||g||_infinity. (LCK3)

An explicit admissible q in terms of BMK's exponent p>1 is

    q=(3p-1)/(p+1)>1.                                   (LCK4)

The exceptional measure in LCK2 is the occupation before the second
velocity jump. It need not consist only of atoms. The estimate asserts
asymptotic uniform integrability as epsilon tends to zero, with that
explicit finite-clock remainder. It is not a full absolute-continuity
claim for every fixed epsilon.

## LCK2. Conditional two-flight occupation has an explicit density bound

Consider an arbitrary stopping time tau with retained state (x,v),
and let S_1,S_2 be the next two velocity jump times. On the first
flight V=v; after the next jump of sign sigma it is v+sigma epsilon
until S_2. This uses the assumption that there is no other velocity
noise between the counted jumps.

The predictable rate bounds imply, conditionally on the past at tau,

    P(S_1-tau in ds, sign=sigma | F_tau)
                  <=[Lambda/(2epsilon^2)]e^(-lambda s/epsilon^2)ds.

Indeed the conditional survival probability is at most
e^(-lambda s/epsilon^2), by the lower compensator bound, and its
marked hazard is at most Lambda/(2epsilon^2). After S_1, the conditional
probability of another jump-free interval of length u is at most
e^(-lambda u/epsilon^2), by the same argument in F_(S_1).
These inequalities remain valid with external randomness in the rate;
no future rate path is conditioned on or declared independent.

For any nonnegative deterministic test g, the conditional expectation
of its occupation on [S_1,S_2) is therefore bounded by

    sum_(sigma=+-1) [Lambda/(2epsilon^2)]
       int_(s,u>=0) e^(-lambda(s+u)/epsilon^2)
            g(tau+s+u, x+v(s+u)+sigma epsilon u) ds du.   (LCK5)

One can restrict the integral to target times <=1, or extend g by zero.
Put ell=s+u and y=v ell+sigma epsilon u. The absolute Jacobian from
(s,u) to (ell,y) is epsilon. The two signs cover the two halves of
|y-v ell|<epsilon ell. Thus the conditional two-flight occupation is
dominated by the density kernel

    K_epsilon(ell,y;v)
       =[Lambda/(2epsilon^3)]e^(-lambda ell/epsilon^2)
                           1_{|y-v ell|<epsilon ell},
    ell>0.                                               (LCK6)

Its total mass is Lambda epsilon^2/lambda^2. Both ordinary time and
position have been retained in this calculation.

## LCK3. Decomposition at actual jump births and Campbell payment

Write S_j for the successive actual jump times, with S_0=0. For almost
every t with N_t>=2, exactly one index j>=1 has

    S_(j+1)<=t<S_(j+2).

Apply LCK5--6 conditionally at the ACTUAL source S_j and sum over j>=1.
This partitions the occupation after S_2; it does not repeatedly count
the same target time. Campbell's formula for the original compensator
then bounds the jump-source measure by

    E sum_(j>=1) F(S_j,X_(S_j),V_(S_j))
       =E int_0^1 [a_s/(2epsilon^2)]
          [F(s,X_s,V_s+epsilon)+F(s,X_s,V_s-epsilon)]ds     (LCK7)

for nonnegative deterministic F supported in source times <=1.
Predictable left limits can be used; they coincide dt-almost everywhere.

The velocity shifts in LCK7 move the center of LCK6 by at most
epsilon ell. Consequently the regular occupation after S_2 is bounded,
against nonnegative g, by

    C epsilon^(-5) int_(s=0)^1 int_(ell=0)^(1-s)
       e^(-lambda ell/epsilon^2)
       E int_R 1_{|x-X_s-ell V_s|<2epsilon ell}
                                             g(s+ell,x) dx d ell ds. (LCK8)

Here C depends only on Lambda. The source time is s and the target
time is t=s+ell. The expectation in LCK8 is the OLD actual law at s;
there is no new receiving population or uncharged future law.

The remaining occupation has N_t<=1. Each waiting time, conditionally
on its starting past, has mean at most epsilon^2/lambda. Hence

    E min(S_2,1)<=E S_2<=2epsilon^2/lambda.                 (LCK9)

This is the exceptional mass in LCK2.

## LCK4. One fixed BMK observation age pays every flight lag

Choose h_0=C_0 epsilon^2, enlarging the structural BMK constant so
C_0>=1. Extend the actual process after time one, if necessary, with
a constant rate in [lambda,Lambda], up to 1+h_0. The law before one
is unchanged. Its covariance and fourth-moment bounds are

    A_s=a_s/2 in [lambda/2,Lambda/2],
    int w^4 n_s(dw)=a_s epsilon^2<=Lambda epsilon^2.

BMK supplies a fixed exponent p>1 and a structural amplitude a_*>0.
At each source time s<=1, convolve the characteristic-coordinate phase
law (X_s-sV_s,V_s) with the centered Gaussian of covariance

    2 a_* Sigma_(s,s+h_0),
    Sigma_(s,s+h_0)=int_s^(s+h_0) (-r,1) tensor (-r,1) dr.

Return this observation to PHYSICAL phase at time s; call its density
f_s(x,v). The shear has determinant one. BMK and the actual velocity
second moment give

    int_0^1 int f_s(x,v)^p dx dv ds<=C,
    int_0^1 int (1+v^2)f_s(x,v) dx dv ds<=C.               (LCK10)

The constants are independent of epsilon because 1+h_0<=1+C_0.
For any ell>=0 let g_s^ell be the spatial density of the projection
x+ell v of THIS SAME observed phase. Explicitly,

    g_s^ell(x)=E gamma_(s_ell^2)(x-X_s-ell V_s),
    s_ell^2=2 a_* int_0^(h_0)(ell-r)^2 dr
           =2a_*h_0[(ell-h_0/2)^2+h_0^2/12].             (LCK11)

Here gamma_(s^2) is the centered Gaussian density of variance s^2.
In particular

    c epsilon^2(ell+h_0)^2<=s_ell^2
                                      <=C epsilon^2(ell+h_0)^2.

For example (r^2-r+1/3)>=(r+1)^2/36 for r>=0 proves a sufficient
lower bound after scaling by h_0. On |y|<2epsilon ell, the Gaussian
exponent y^2/(2s_ell^2) is structurally bounded. Therefore

    1_{|y|<2epsilon ell}
       <=C epsilon(ell+h_0) gamma_(s_ell^2)(y).            (LCK12)

This works also when ell is much smaller than h_0. It is essential
to retain the projection x+ell v of the fixed-age observation, instead
of incorrectly replacing its center by x+h_0 v.

## LCK5. Uniform projected L^q and the integrable lag weight

The phase density f_s(y-ell v,v) has the same L^p norm and velocity
moment as f_s, for every fixed ell. If A(s,y)=int f_s(y-ell v,v)^p dv
and B(s,y)=int(1+v^2)f_s(y-ell v,v)dv, splitting the v integral at
radius R and optimizing gives

    g_s^ell(y)<=C A(s,y)^(2/(3p-1)) B(s,y)^((p-1)/(3p-1)).

Raising to q=(3p-1)/(p+1), then applying Holder in (s,y), and using
LCK10 proves

    sup_(ell>=0) ||g_s^ell(y)||_(L^q(ds dy;0<s<1))<=C.     (LCK13)

Insert LCK12 into LCK8. The regular actual occupation is dominated by
the deterministic density

    mbar_epsilon(t,x)
        =int_0^t w_epsilon(ell) g_(t-ell)^ell(x)d ell,
    w_epsilon(ell)
        =C epsilon^(-4)(ell+h_0)e^(-lambda ell/epsilon^2).  (LCK14)

Its lag weight has a uniform integral:

    int_0^infinity w_epsilon(ell)d ell
           =C[lambda^(-2)+C_0 lambda^(-1)].               (LCK15)

For each fixed ell, translating source time s to target time t=s+ell
and restricting to ell<t<1 cannot increase the L^q norm in LCK13.
Minkowski's inequality and LCK15 therefore give

    ||mbar_epsilon||_(L^q((0,1)xR))<=C.                  (LCK16)

Domination against every nonnegative Borel test implies that the actual
occupation after S_2 has a density r_epsilon<=mbar_epsilon almost
everywhere. Equations LCK9 and LCK16 prove LCK2--3.

## LCK6. Exact scope and next extension

The argument permits arbitrary predictable even rates, including rates
depending on an initial tag. It uses the ordinary-time compensator,
the literal kinetic identity, the absence of any velocity motion between
the counted jumps, and the fixed nearest-neighbor jump size. It does
not condition on a future rate path. The spacetime estimate retains
physical time and controls arbitrary Borel subsets of (t,x).

For example, for every Borel E of finite Lebesgue measure,

    mu_epsilon(E)<=2epsilon^2/lambda+C |E|^(1-1/q).         (LCK17)

HQC's deterministic-grid latent slopes do not satisfy the conditional
ordinary-time waiting-density bound in LCK2. They therefore do not
contradict this theorem. The original stable-like process does have
infinitely many smaller velocity jumps between any two selected coarse
jumps. Its position during those intervals is not the affine expression
in LCK5, so LCK6 cannot be applied to it without a new argument.

The next extension to test is a finite jump-size range with every
nonzero mark comparable to epsilon. An extension to arbitrary smaller
marks, or to an infinite-activity residual, is a separate obligation.
This theorem isolates a genuine anti-coding effect of the actual clock;
it does not claim the unrestricted Holder result.

