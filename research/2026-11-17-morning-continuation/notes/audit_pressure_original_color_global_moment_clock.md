# All-order fixed-noise original-color current from global moments

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **OGC27**, version 1.
Status: complete auxiliary proof; separate audit requested.

This supplements OCL27 with an all-order alternative. It avoids a uniform
conditional third-moment assertion by using original-color likelihood
ratios and separate GLOBAL moments. Its observation-width loss is larger.
The exact Holder target, shrinking-noise current gate, and literal recent
source remain unresolved.

## 1. Same actual law and statement

Use the globally extended constructed natural law and original eta-product
birth of OCL27, with compact initial X and immutable original color I.
Keep the same row, all tails, and a positive elapsed-time strip. Write

    P=d+2sigma, 0<sigma<2,

and assume

    P>3,      d<beta<P.                            (OGC1)

The first condition supplies global third path moments, and the second
supplies a global beta path moment. **No moment of order beta+3 is used.**
For every original dimension and order, P>3 can be obtained if necessary
by NML's fixed-dimensional full native rebuild. The dimension and profile
must be fixed before the native defect limit; no transformed-law
projection is asserted.

Observe `Y=X_t+epsilon Z` with Student exponent beta as in OCL27.
Let `pi_i=P(I=i)`, `pi=pi_0 pi_1`, and use the same exact zero-ridge
affine notation `m,p,r,Sigma,b,e,R(y),R,T`. Let

    Phi_sigma(epsilon)=epsilon,                    sigma<1;
                       epsilon log(1/epsilon),      sigma=1;
                       epsilon^(2/(1+sigma)),       sigma>1.

Then, for sufficiently small positive epsilon,

    R >=c pi Phi_sigma(epsilon) epsilon^(3beta-2d), (OGC2)

and

    2 int m |E_y[e A tensor A]:grad b|dy
       <=C epsilon^(-1-beta) Phi_sigma(epsilon)^(-1) pi,
                                                               (OGC3)

hence

    2 int m |E_y[e A tensor A]:grad b|dy
       <=C epsilon^(-1-4beta+2d)
                         Phi_sigma(epsilon)^(-2) R. (OGC4)

All constants are independent of the original color masses, including
arbitrarily rare birth colors. If pi=0, both sides vanish. Constants
retain beta, the fixed initial compact set, and the elapsed-time strip.
They are independent of coefficient smoothness at the constructed stage.

The positive-power bound OGC2 tends to zero with epsilon and is not a
nonvanishing coarse face. OGC4 is a fixed-noise linear clock, not a tight
clock on PFF's polynomial shrinking-noise windows.

## 2. Original-color likelihood ratios

Normalize each positive-mass original color sublaw to a probability,
and let f_i(y) be its output density. Since its initial velocity is eta
independently of the original spatial/color state, NML gives uniform
global moments of every order below P, separately for each color.
This applies at beta and at three without adding their exponents.

The elementary Student comparisons OCL5 and a uniform compact-mass ball
of X_t give

    c epsilon^(beta-d)<y>^(-beta)
       <= f_i(y) <= C epsilon^(-d)<y>^(-beta).       (OGC5)

Only `E_i<X_t>^beta<=C` is needed in the upper bound. There is no
weighted joint beta-plus-velocity moment here. For completeness, the
upper comparison follows from
`k_epsilon(y-x)<=C epsilon^(-d)<x>^beta<y>^(-beta)`.
The lower comparison follows by restricting to a fixed compact x ball,
where `k_epsilon(y-x)>=c epsilon^(beta-d)<y>^(-beta)`.

Because `m=pi_0 f_0+pi_1 f_1`, the posterior color probabilities obey

    p_i(y)=pi_i f_i(y)/m(y)<=K_epsilon pi_i,
    K_epsilon=C epsilon^(-beta)>=1.                (OGC6)

Consequently

    r(y)=p_0(y)p_1(y)
       <=K_epsilon min(pi_0,pi_1)
       <=2 K_epsilon pi.                          (OGC7)

This is a likelihood-ratio statement for ORIGINAL product-born colors,
not a future-reward-conditioned sublaw.

The raw-position Brier risk has the exact form

    B=int m r
      =pi int f_0 f_1/(pi_0 f_0+pi_1 f_1).

The quotient is at least min(f_0,f_1), so OGC5 yields

    c epsilon^(beta-d) pi <=B<=pi.                 (OGC8)

The upper bound is ordinary conditional variance reduction. The lower
bound is an actual Student-tail overlap; it does not assert overlap of
the unblurred spatial laws.

## 3. A homogeneous affine-risk lower bound

MAL supplies the per-color covariance floor
`Sigma_i>=kappa Id`, with `kappa=c Phi_sigma(epsilon)>0`.
For `Delta=mu_1-mu_0`, ZAF's exact rank-one identity gives

    R(y)>=kappa r(y)/(kappa+r(y)|Delta(y)|^2).

Weighted Cauchy--Schwarz therefore gives

    R>=kappa B^2/[kappa B+int m r^2|Delta|^2].       (OGC9)

The between-color covariance is part of the actual mixed covariance:

    r|Delta|^2<=tr Sigma.

Using OGC7 and the actual global second moment yields

    int m r^2|Delta|^2
       <=2 K_epsilon pi int m tr Sigma
       <=C K_epsilon pi.                          (OGC10)

Also `kappa B<=C K_epsilon pi` for small epsilon. Insert OGC8--10
into OGC9 to get

    R>=c kappa pi epsilon^(2(beta-d))/K_epsilon,

which is OGC2. The color dependence is linear in pi, not pi squared;
the posterior color bound is retained when controlling the denominator.

## 4. Split the current before using global third moments

Let `A=V-E_y V`, and split the exact residual pressure as

    H=E_y[e A tensor A]=H_0-H_1,
    H_0=E_y[(I-p)A tensor A],
    H_1=E_y[(b dot A)A tensor A].                  (OGC11)

The conditional affine projection gives

    |b|<=kappa^(-1/2)sqrt(r),
    |grad b|_F<=C epsilon^(-1)kappa^(-1/2)sqrt(R(y))
             <=C epsilon^(-1)kappa^(-1/2)sqrt(r).   (OGC12)

The derivative bound is the exact ARS covariance-metric residual-score
projection, followed by the same MAL floor. Since r<=1/4, it also gives
the uniform bound `|grad b|_F<=C epsilon^(-1)kappa^(-1/2)`.

For the first pressure part,

    int m |H_0|_F<=E[|I-p(Y)||A|^2].

Use `|A|^2<=2|V|^2+2|E_y V|^2`. Under actual color i, the error
`|I-p|` is the posterior of the other color. Thus OGC6 and the
separate normalized color second moments imply

    E[|I-p||V|^2]
      <=K_epsilon pi (E_0|V|^2+E_1|V|^2)
      <=C K_epsilon pi.                           (OGC13)

For the conditional-mean term, `E_y|I-p|=2r`, so OGC7 and conditional
Jensen give

    E[|I-p||E_y V|^2]
       =2 int m r|E_y V|^2
       <=C K_epsilon pi E|V|^2
       <=C K_epsilon pi.                          (OGC14)

Therefore `int m |H_0|_F<=C K_epsilon pi`. Pairing with the uniform
derivative bound from OGC12 gives

    int m |H_0:grad b|
       <=C epsilon^(-1)kappa^(-1/2)K_epsilon pi.   (OGC15)

For the second pressure part, keep the TWO small coefficient factors:

    |H_1:grad b|
       <= |b| |grad b|_F E_y|A|^3
       <= C epsilon^(-1)kappa^(-1)r E_y|A|^3.

Now use OGC7 and the GLOBAL centered third moment, which conditional
Jensen bounds by a fixed multiple of E|V|^3:

    int m |H_1:grad b|
       <=C epsilon^(-1)kappa^(-1)K_epsilon pi.     (OGC16)

This argument never asserts a uniform conditional third moment. The
coefficient r is bounded before integrating that moment. Since
kappa<=1 after shrinking epsilon_*, OGC15--16 prove OGC3. Dividing
by the proved positive lower bound OGC2, when pi>0, gives OGC4.

## 5. Exact scope and scaling limitation

ZAF's immutable ordinary collision estimate now gives

    -dR/dt <=[2C_L+C epsilon^(-1-4beta+2d)
                              Phi_sigma(epsilon)^(-2)]R-J/2.

At sigma=1 the logarithmic MAL gain is retained as a squared inverse
logarithm. If one suppresses that improvement and writes
`a_sigma=min(1,2/(1+sigma))`, the width-power clock is

    epsilon^(-q), q=1+4beta-2d+2a_sigma.

This is worse than OCL's q on its sigma>3/2 scope. The advantage here
is that the only joint-law moment requirements are separate beta and
three; after a fixed native rebuild it applies to every order.

None of these polynomial width losses is paid on the existing native
observation path. OGC2 is itself only polynomial, while PFF's selected
or averaged fine upper bound is logarithmic in the native defect.
Those two bounds do not contradict one another. The physical Gronwall
factor from the displayed clock is still more expensive.

A changing observation width and any actual renewal source have their
own exact derivatives. OGC does not change their priors or supply a
source sign. Its conclusion is an ordinary same-prior fixed-width
estimate, not a resolution of the source-minus-dissipation gate.

## Sources and provenance

This proof uses the complete frozen NML v2 (`4e3c82f3e99140dcb5623cce6f500514d923e758`),
MAL26 v2 (`339fb2fb8f461747a991a78c011f0af2b1660066`), ZAF26 v2
(`d2c5c15fb8a85feff665ae64adb598835bb55ad9`), and ARS26 v2
(`1d6a1b228045c2575974a15936762c43e79e1c7d`). Their complete statements
and relevant proofs were read. OCL27 supplies only the elementary kernel
comparison, which is restated in Section 2. The new calculation is the
original-color likelihood bound, its homogeneous risk denominator use,
and the global-moment splitting of the joint current.

The observations about the PFF fine bound use its complete v1 note
`research/2026-11-16-evening-continuation/notes/fourier_raw_position_fine_window_and_coarse_face_obligation.md`.
No sharper source, density, or unblurred overlap premise is inferred.
