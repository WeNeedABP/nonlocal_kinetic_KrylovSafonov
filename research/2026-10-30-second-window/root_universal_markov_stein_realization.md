# A universal stationary Markov realization of the bounded Stein kernel

Date: 2026-10-30. Author: `/root`.
Status: variational reconstruction, subject to independent audit. This
strengthens SDR's stationary realization without imposing a smoothness
hypothesis on the original Gaussian tilt. It is not a kinetic density
or spatial communication theorem.

Inputs: SDK's explicit kernel, Git blob
`793d9e87978f113b1b146d3c265e72f5d867919b`, and the smooth approximations
and tightness proved in SDR, Git blob
`ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4`.
For every normalized even f with `a<=f<=b`, let `p=f g`, where g is
the standard Gaussian density, and let `ell I<=tau_f<=L I` be SDK's
Borel matrix. The exact distributional identity is

    div(p tau_f)=-z p.                                  (UMR1)

The new point is that the SMOOTH STATIONARY laws in SDR converge for
each fixed f along their full sequence, and the limit is Markov. Their
limit therefore defines a universal Borel stationary path-law kernel
on the entire Polish parameter space F. No arbitrary-initial-point
martingale-problem uniqueness is asserted or needed.

## UMR1. Closed coercive forms on one Gaussian Sobolev space

Let H=L2(g) and V=H1(g), with norm
`integral (u^2+|grad u|^2)g`. Define on L2(p)

    E_f(u,v)=(1/2) integral grad u.tau_f.grad v p,
    domain(E_f)=V.                                     (UMR2)

All L2(p) norms are equivalent to the H norm, and E_f plus the L2(p)
norm is uniformly equivalent to the V norm. Thus this is a densely
defined closed symmetric nonnegative form. The weak gradient chain
rule for contractions shows the Markov contraction property.

For lambda>0 and h in H, Lax--Milgram gives a unique u=R_(f,lambda)h
in V satisfying

    lambda integral u phi p+E_f(u,phi)=integral h phi p,
    for every phi in V.                               (UMR3)

The resolvent is self-adjoint and positive as an operator on L2(p),
has norm at most 1/lambda, and obeys the resolvent identity by
subtracting its weak equations. It therefore defines a self-adjoint
nonnegative operator A_f with R_(f,lambda)=(lambda+A_f)^(-1).
Its semigroup is `P_(f,t)=exp(-t A_f)`.

The positivity and L-infinity contraction do not require an unproved
kernel theorem: test UMR3 with the negative part of u, and with
`(u-M/lambda)^+` when h<=M, then use the resolvent Euler formula for
P_t. Constants belong to V, and UMR3 gives `lambda R_lambda 1=1`;
the semigroup consequently preserves one. Symmetry and preservation
of one imply invariance of p.

## UMR2. Compactness of Gaussian H1 into Gaussian L2

For smooth compact u, integration by parts in div(z u^2 g) yields

    integral |z|^2 u^2 g
       =d integral u^2 g+2 integral u z.grad u g
       <=d integral u^2 g+(1/2) integral |z|^2 u^2 g
                                      +2 integral |grad u|^2 g.

Hence

    integral |z|^2 u^2 g
                    <=2d integral u^2 g+4 integral |grad u|^2 g. (UMR4)

Approximation extends UMR4 to V. It gives uniformly small L2(g)
tails for every bounded set in V. On each bounded ball the Gaussian
weight is bounded above and below by positive constants, so ordinary
local Sobolev compactness applies. A diagonal plus UMR4 proves that
the embedding V into H is compact. This is the compactness input used
below; no spatial coefficient regularity enters it.

## UMR3. Strong convergence of the varying-weight resolvents

Write f_n for SDR's OU regularizations, p_n=f_n g, and tau_n=tau_(f_n).
SDK gives

    f_n -> f in L1(g),
    tau_n -> tau_f in L1(g),
    f_n tau_n -> f tau_f in L1(g),                       (UMR5)

with common boundedness and positive ellipticity. Let
`u_n=R_(f_n,lambda) h_n`, where h_n->h in H. UMR3 and coercivity bound
u_n uniformly in V. On any subsequence, UMR2 gives a further subsequence
such that u_n->u strongly in H and grad u_n converges weakly in L2(g).

For a smooth compact test phi, the coefficient vector
`f_n tau_n grad phi` converges STRONGLY in L2(g). Indeed it is bounded,
and its squared difference is bounded by a fixed constant times its
absolute difference, whose integral tends to zero by UMR5. Thus the
gradient term passes against the weakly converging grad u_n.
The zero-order and right-hand terms pass by strong L2 convergence
and bounded convergence in measure of f_n to f. The limiting equation
is UMR3. Density of smooth compact tests in V extends it to all V.
Uniqueness identifies u=R_(f,lambda)h. Every subsequence has this same
limit, so

    R_(f_n,lambda) h_n -> R_(f,lambda)h strongly in H.   (UMR6)

No uniform continuity in f of a pointwise coefficient was used.

## UMR4. Put the operators in one Hilbert space and pass the semigroups

For this fixed f define the isometry

    U_n:L2(p_n)->L2(p),      U_n h=sqrt(f_n/f) h.

Both U_n and U_n^(-1), viewed between the equivalent Gaussian L2 spaces,
converge strongly to the identity. This follows by bounded convergence
in measure, first on bounded h and then by L2 approximation. UMR6
therefore gives strong resolvent convergence of the self-adjoint
operators `U_n A_(f_n) U_n^(-1)` to A_f on L2(p).

For completeness, the corresponding semigroup convergence follows
directly from the resolvents. For each positive integer m use

    exp(-t A)=lim_(m->infinity)(I+t A/m)^(-m).

For nonnegative self-adjoint A the error in operator norm is at most
`sup_(r>=0)|exp(-r)-(1+r/m)^(-m)|`, which tends to zero independently
of A. At fixed m the strong convergence of the bounded resolvents
implies strong convergence of their m-fold product. Let m grow only
after taking n to infinity. Undoing U_n proves, for each t>=0,

    P_(f_n,t) h -> P_(f,t)h strongly in H,
    for every h in H.                                  (UMR7)

The varying-input version also follows from the uniform L2 operator
bounds after identifying the equivalent spaces.

## UMR5. Full stationary finite-dimensional convergence and a Borel kernel

For bounded continuous state tests h_0,...,h_m at increasing times,
the smooth stationary expectation is the iterated semigroup expression

    integral h_0 P_(f_n,t_1-t_0)
       [h_1 P_(f_n,t_2-t_1)[...h_m...]] p_n.            (UMR8)

Multiplication by each h_i is a bounded L2 operator. Apply UMR7 from
the innermost bracket outward. All bracketed functions are uniformly
bounded by the product of the sup norms, since the semigroups are
Markov contractions. The final integral converges by UMR5 and L2
convergence to the same expression with f in place of f_n.

SDR supplies tightness of these stationary continuous-path laws,
uniformly on every finite time interval, through Gaussian stationary
moments and bounded quadratic covariance. Thus every path subsequential
limit has the finite-dimensional distributions just determined in
UMR8. Continuous paths and a rational-time determining class make
that limit unique. The FULL sequence of stationary laws converges:

    R_(f,n) -> R_f on C(R,R^d), for EVERY f in F.         (UMR9)

Its finite-dimensional distributions are stationary, reversible and
Markov with the semigroup P_(f,t). This defines the Markov property
relative to the natural past, completed under the stationary law.
The Borel maps f->R_(f,n) were proved in SDR. Their pointwise weak
limit f->R_f is therefore a Borel map into the Polish probability
space on continuous paths. This gives one universal all-parameter
kernel; no parameterwise choice of subsequence is required.

The same argument verifies that SDR's joint construction with any
parameter distribution pi yields exactly pi(df)R_f. For bounded
continuous cylinder tests this follows from the pointwise convergence
just proved and dominated convergence; tightness then identifies the
whole joint limit. Thus the universal refinement is compatible with
the already audited same-law attachment, rather than a replacement
physical law.

## UMR6. Exact generator and dilation martingale

For phi in C_c^infinity, UMR1 implies in distributions

    -(A_f phi)(z)
         =(1/2)tau_f(z):D^2 phi(z)-(1/2)z.grad phi(z).   (UMR10)

The right side is bounded with compact support, hence lies in L2(p).
Integration by parts against V, first on smooth compact tests and then
by density, puts phi in the operator domain and proves UMR10 exactly.
The semigroup identity and its Markov finite-dimensional laws give
the martingale problem with this generator under stationary R_f.
Alternatively SDR4 passes the same identity through stationary
occupation. Both arguments identify the original Borel tau_f.

By the already established path tightness R_f has continuous paths.
Localized coordinate and quadratic-coordinate tests give its drift
`-Z/2` and quadratic covariance `tau_f(Z)dt`. Thus

    Y_u=sqrt(u) Z_(log u), u>0,

is the continuous dilation martingale with covariance
`tau_f(Y_u/sqrt(u))du`. SDR's L2/Doob entrance argument gives Y_0=0.
The process Y is time-inhomogeneous Markov for positive u; its entrance
at zero is deterministic. This is the needed stationary-to-dilation
realization. It does not assert uniqueness for every exceptional fixed
starting point of the original Borel OU martingale problem.

## UMR7. Original-future payoffs now have actual progressive Doob projections

Fix an attached physical bridge and condition on its permitted original
prehistory and common-clock data. Let F be a bounded functional of the
ORIGINAL physical path, possibly of its future, and put
`psi(w)=E[F|prehistory,Y_1=w]`. Endpoint-disintegrated attachment makes
the remaining original data independent of the auxiliary bridge given
that endpoint. The Markov property just established implies

    E[F|prehistory, Y_r for 0<=r<=u]
       =E[psi(Y_1)|Y_u]
       =P_(f,-log u) psi(Y_u/sqrt(u)),                  (UMR11)

where psi is interpreted in normalized endpoint coordinates. Thus the
single-state posterior in EIC is the ACTUAL progressive Doob martingale
of F along the bridge. EIC's centered L2 and entropy bounds now apply
to this progressive process, not only its state projection.

For `B_u=E[F|prehistory,bridge past through u]`, EIC consequently gives

    E[|B_u-B_0|^2|prehistory]
                     <=u^(2 kappa) Var(F|prehistory),
    integral_0^1 E[|B_u-B_0|^2|prehistory] du/u
                     <=Var(F|prehistory)/(2 kappa).     (UMR12)

Here `B_0=E[F|prehistory]`. Conditional Jensen pays the endpoint
conditional variance when F contains additional original randomness.
Use the ordinary right-continuous square-integrable Doob version.
The assertions above need only its conditional expectations at fixed
times and the L2 entrance bound. No continuity of this Doob process,
martingale representation theorem, or pointwise gradient formula is
inserted merely from continuity of the state paths.

To avoid using an unproved martingale representation at a Borel
coefficient, this note does not identify a pointwise gradient formula
for dB or its cross variation with Y. Its total square-integrable
martingale energy satisfies the usual bound

    E[<B>_1|prehistory]<=Var(F|prehistory),              (UMR13)

with the bracket interpreted for its square-integrable martingale
version. The weighted cross-current or source produced by spreading a
physical endpoint birth along this bridge still needs an exact weak
calculation. Neither UMR11 nor UMR12 removes the conditional incoming
history, which remains fixed in these statements.
