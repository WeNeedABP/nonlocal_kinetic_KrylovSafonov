# Full phase Krylov control after the third actual jump

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: TJK. Status: complete auxiliary candidate; independent
audit requested. This is an all-dimensional finite-activity theorem.
The remainder is defined by the monotone actual jump count, which also
gives a forward equation with one bounded birth measure.

Inputs: BMK, frozen `d9479933fac674a83de5cc395096947959744770`, its audit
`cfb7f7f2e9a1251c8dfc5b17c09856e1f5ee73b1`, and the actual-clock / Gaussian
rectangle mechanism in LCK and APK. Root independently reconstructed
the dyadic gap powers below before this proof was frozen.

## TJK1. Precise finite-clock assumptions and conclusion

Fix d>=1 and 0<epsilon<=1. Let V be an existing purely discontinuous
martingale in R^d with no continuous part or other drift, and let X'=V.
Its predictable jump compensator has the form

    n_t(dw)dt=k_t(w)dw dt,
    k_t(w)=k_t(-w),
    0<=k_t(w)<=M_1 epsilon^(-d-2) 1_{|w|<=R epsilon},
    n_t(R^d)>=lambda_0 epsilon^(-2),
    lambda_A I <= (1/2)int ww^T n_t(dw) <= Lambda_A I. (TJK1)

All displayed constants are positive and fixed. The row may depend on
the entire retained history and an initial tag. Its total rate is at
most `M_0 epsilon^(-2)`, where `M_0=M_1|B_R|`. In particular it has
finite activity and the physical velocity is constant between jumps.
There is no lower bound on each individual mark density and no lower
cutoff on nonzero mark size. Take deterministic initial phase; a fixed
Galilean transformation removes it without changing phase Lebesgue
measure.

Let S_j denote the j-th actual velocity jump and let N_t be the actual
jump count. There are structural q>1 and C<infinity such that

    E[1_{N_t>=3} delta_(t,X_t,V_t)]dt
           =r_epsilon(t,x,v)dt dx dv,
    ||r_epsilon||_(L^q((0,1)xR^(2d)))<=C,             (TJK2)

whereas the complementary occupation satisfies

    E min(S_3,1)<=3epsilon^2/lambda_0.                (TJK3)

Thus every nonnegative Borel g obeys

    E int_0^1 g(t,X_t,V_t)dt
       <=C||g||_(L^(q'))+(3epsilon^2/lambda_0)||g||_infinity. (TJK4)

If p>1 is BMK's exponent for these covariance bounds, an explicit
choice is

    theta=1/(2d),
    1/q=1-theta+theta/p.                             (TJK5)

This is weaker than APK's exponent in d=1 but works in every dimension
without an annular lower cutoff. It still does not allow an additional
infinite smaller-jump process.

## TJK2. Conditional two-jump phase kernel at a stopping birth

Condition at an actual stopping source tau with retained state (x_0,v_0).
Let s be the waiting time to the next jump, r the gap from that jump to
the following one, and u the age after the second next jump before a
third next jump. Write w_1,w_2 for the first two marks. The literal
affine-flight identity is

    ell=s+r+u,
    X_(tau+ell)=x_0+ell v_0+(r+u)w_1+u w_2,
    V_(tau+ell)=v_0+w_1+w_2.                          (TJK6)

The conditional next-event density is bounded by

    M_1 epsilon^(-d-2) exp(-lambda_0 s/epsilon^2)
                         ds dw,  |w|<=R epsilon.

Indeed survival up to s is at most the displayed exponential, while
the predictable marked hazard is bounded by the deterministic density
in TJK1. This remains valid with arbitrary past dependence. Repeat at
the first jump and use the same survival bound after the second jump.
For a nonnegative test g, conditional occupation on the third flight
is therefore dominated by the integral of g at TJK6 against

    M_1^2 epsilon^(-2d-4) exp(-lambda_0(s+r+u)/epsilon^2)
                           ds dr du dw_1 dw_2.        (TJK7)

All time variables are nonnegative, both marks have size at most
R epsilon, and target times can be restricted to <=1 by setting g=0
outside the time interval. No future rate path has been conditioned on.

For fixed positive r and fixed u, the map from `(w_1,w_2)` to the phase
increments

    y=ell v_0+(r+u)w_1+u w_2,
    z=w_1+w_2

has absolute determinant r^d. Change `(s,r,u)` to `(ell,r,u)`, where
`0<r<ell` and `0<u<ell-r`, and integrate u after enlarging the phase
support. If the middle gap is restricted to a Borel interval I, the
conditional kernel in `(ell,y,z)` is at most

    C epsilon^(-2d-4) exp(-lambda_0 ell/epsilon^2)
       H_I(ell)
       1_{|z|<=2R epsilon}1_{|y-ell v_0|<=2R epsilon ell},
    H_I(ell)=int_(I intersect (0,ell)) (ell-r)r^(-d)dr. (TJK8)

The short-gap singularity r^(-d) is retained. Integrating it all the
way to zero in this pointwise bound would be invalid.

## TJK3. Actual birth payment and dyadic gap pieces

For almost every target t with N_t>=3, the unique index
`j=N_t-2>=1` satisfies

    S_(j+2)<=t<S_(j+3).

Thus the third flights following actual sources S_j, j>=1, partition
the whole occupation after S_3. Split the middle gap
`S_(j+2)-S_(j+1)` into

    I_*= [epsilon^2,infinity),
    I_k= [2^(-k-1)epsilon^2,2^(-k)epsilon^2), k>=0.    (TJK9)

Endpoint conventions on these intervals are immaterial; waiting times
have absolutely continuous conditional distributions. Let mu_* and
mu_k be the resulting positive occupation measures.

Campbell's exact actual-birth identity is

    E sum_(j>=1) F(S_j,X_(S_j),V_(S_j))
       =E int_0^1 int F(a,X_a,V_(a-)+w_0)n_a(dw_0)da. (TJK10)

The total rate is at most M_0 epsilon^(-2) and |w_0|<=R epsilon.
Insert TJK8 and only then bound the source velocity shift. For each
piece I, its occupation is dominated against nonnegative g by

    C epsilon^(-2d-6) int_0^1 da int_0^(1-a) d ell
       exp(-lambda_0 ell/epsilon^2)H_I(ell)
       E int g(a+ell,x,v)
           1_{|v-V_a|<=3R epsilon}
           1_{|x-X_a-ell V_a|<=3R epsilon ell}dx dv.   (TJK11)

The source time is a and the target time is t=a+ell. The expectation
is the original actual law at a. There is no new receiving process.

## TJK4. BMK and the cost of a short middle gap

The maximum jump is R epsilon and the fourth moment is at most a
structural multiple of epsilon^2. A fixed structural rescaling of
(X,V) by max(R,1) meets BMK's maximum-jump normalization. Choose one
BMK age `h_0=C_0 epsilon^2` and extend the process after one if needed
for its time rectangle. The physical BMK copy at source a, sheared by
`(x,v)->(x+ell v,v)`, has covariance

    Q_ell=2a_* int_0^(h_0)
             ((ell-r)I,I) ((ell-r)I,I)^T dr.

Choose a structural A large enough that

    D_ell=A diag(epsilon^2(ell+h_0)^2 I,epsilon^2 I)
    satisfies D_ell-Q_ell>=0 for every ell>=0.         (TJK12)

The proof is the same normalized matrix bound as APK4: conjugation by
`diag(epsilon(ell+h_0)I,epsilon I)` gives uniformly bounded Q_ell.
Thus the density

    f_a^ell(x,v)=E gamma_(D_ell)
                           (x-X_a-ell V_a,v-V_a)

is the sheared BMK copy followed by an additional Gaussian convolution.
It obeys

    sup_(ell>=0)||f_a^ell||_(L^p(da dx dv;0<a<1))<=C.  (TJK13)

On the rectangle in TJK11, the Gaussian of covariance D_ell is at least
a structural multiple of
`[epsilon^(2d)(ell+h_0)^d]^(-1)`. Consequently each actual piece has a
density r_I dominated by

    rbar_I(t,x,v)=int_0^t w_I(ell)f_(t-ell)^ell(x,v)d ell,
    w_I(ell)=C epsilon^(-6)(ell+h_0)^d
                       exp(-lambda_0 ell/epsilon^2)H_I(ell). (TJK14)

Put ell=epsilon^2 z and r=epsilon^2 b. Every epsilon power cancels in
the integral of this weight:

    int_0^infinity w_I(ell)d ell
       =C int_0^infinity (z+C_0)^d exp(-lambda_0 z)
          int_(J intersect (0,z)) (z-b)b^(-d)db dz,   (TJK15)

where J=I/epsilon^2. For `J_*=[1,infinity)`, the right side is bounded
by a structural constant. For `J_k=[a_k/2,a_k)`, `a_k=2^(-k)`, it is
at most

    C int_(a_k/2)^(a_k) b^(-d)db
         <=C a_k^(1-d).                              (TJK16)

For d=1 the integral is log 2, so the same bound with exponent zero
is valid. For the large interval, first integrating z from b to
infinity bounds the inner contribution by
`C(1+b)^d exp(-lambda_0 b)`, which is integrable against b^(-d) for
b>=1.

Minkowski's inequality, TJK13, and the source-to-target translation
therefore give

    ||r_*||_Lp<=C,
    ||r_k||_Lp<=C 2^(k(d-1)).                         (TJK17)

This is a density bound for each finite gap piece, not yet a summable
bound over k.

## TJK5. Actual small-gap mass pays the singularity

Let 0<a<=1. At the first next jump after a source birth, the probability
that the following waiting time is at most a epsilon^2 is at most

    1-exp(-M_0 a)<=M_0 a.

At the end of that middle waiting time, the event that it was short is
already measurable. The conditional mean length of the subsequent
flight is at most epsilon^2/lambda_0. By the tower property, the
conditional expected occupation of the third flight with middle gap
at most a epsilon^2 is at most

    (M_0/lambda_0) a epsilon^2.

The expected number of actual source births before one is at most
M_0 epsilon^(-2). Summing these conditional bounds gives

    ||mu_k||=||r_k||_L1<=C 2^(-k).                    (TJK18)

Occupation after time one can be truncated throughout. Equivalently,
one may continue with an admissible constant row to define all waiting
times; this does not alter any old occupation before one.

For theta=1/(2d) and q in TJK5, interpolation of TJK17 and TJK18 gives

    ||r_k||_Lq
       <=||r_k||_L1^(1-theta)||r_k||_Lp^theta
       <=C 2^(-k(1-d theta))=C 2^(-k/2).              (TJK19)

The large-gap piece has bounded L^1 mass and bounded L^p norm, hence
also bounded L^q norm. Summing all positive densities in L^q proves
TJK2. Each of the first three waiting times has conditional mean at
most epsilon^2/lambda_0, proving TJK3 and then TJK4.

## TJK6. A monotone forward interface

The density in TJK2 is defined by the adapted, monotone indicator
`1_{N_t>=3}`. Define its nonnegative matrix chord measure by

    G_epsilon(dt dx dv)
      =E[1_{N_(t-)>=3} int ww^T int_0^1(1-theta)
            delta_(t,X_t,V_(t-)+theta w)(dt dx dv)
                                      dtheta n_t(dw)]dt,

with the usual interpretation by integration against test functions.
Its trace has uniformly bounded total mass. The birth measure

    J_(3,epsilon)(dt dx dv)
       =E[1_{N_(t-)=2} int
                 delta_(t,X_t,V_(t-)+w)(dt dx dv)n_t(dw)]dt

has mass `P(S_3<=1)<=1`. The exact forward balance is

    (partial_t+v dot grad_x)r_epsilon
              =sum_(i,j) partial_(v_i v_j)G_epsilon^(ij)
                         +J_(3,epsilon).             (TJK20)

It follows from the jump formula for the count-marked process, as in
ASC2. No differentiation of a retrospective good-block indicator is
needed. This is the interface required for an all-dimensional version
of ASC's measure-source averaging argument.

## TJK7. Scope and remaining target obligation

This theorem covers the phase class in FBN: a bounded continuous mark
density at scale epsilon, total rate of order epsilon^(-2), and a
uniformly elliptic covariance rate. It includes fixed stable annuli
after diffusive normalization. The dimension-independent three-jump
construction uses two continuous marks to fill phase space and pays
arbitrarily short intervening waiting times by their actual probability.

It does not cover a spatial lattice's full phase law, which remains
atomic in velocity, nor a full stable kernel, whose density and total
rate are infinite at small marks. Adding smaller jumps also destroys
the affine formula TJK6. Approximate path closeness is not enough for
the kernel domination on arbitrary Borel sets used here.

The original unrestricted nonlocal kinetic Holder problem remains open
in this investigation. The theorem supplies a rigorous native-clock
mechanism and a usable monotone forward equation in the specified
finite-activity class.

