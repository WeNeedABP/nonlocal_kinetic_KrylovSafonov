# Gaussian structure pays the full physical contact error at every stable order

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **GCT37**.
Status: proved auxiliary same-prior, all-mark physical-generator estimate
for every fixed `0<sigma<2`. Independent audit requested. The material
derivative, actual source feasibility of a posterior row, and literal
observer copy are not compared by this estimate.

## 1. Exact inputs, scope, and conclusion

Read NPP37,
`root_native_polynomial_price_and_true_receiver.md`, exact Git blob
`2bc596e5b06553e3ab1baf0f64a43b0b44d136dd`, with this author's
independent audit `b43ab0a11e0b2e36db4f191c85d87ea9e53f896c`;
NBO37, `potential_bounded_negative_power_obstacle_and_price_contact.md`,
exact `4dbc1d752be9b8ad392dd9168024601c231a18cd`; and PCT37,
`potential_native_obstacle_physical_contact_transfer.md`, exact
`8ca275181bd386407e3e4a48bbf925e8f26f324c`. NBO/PCT were read in full.
The root and this author independently checked their scalar contact,
semiconcavity, and price-moment calculations. A separate root audit is
being recorded. The new argument here uses the Gaussian moment-generating
identity to control the negative curvature that PCT deliberately left
uncontrolled. The root and potential agent independently confirmed the
weighted contact strengthening used in Section 2.

Retain the actual native law and all the declared fixed-stage and
positive elapsed-time/observer-age restrictions of NPP. The marginal
`mu=mu_p` may depend on p and has mass M. Its actual row is unchanged.
Let `Gamma=p Sigma`, where Sigma ranges in a fixed positive matrix band.
Physical marks have the same fixed-terminal map `L`; derivatives below
are taken in the physical directions `L e`. Their constants are uniform
on the chosen age band. Assume exactly the native fixed global phase
Lipschitz bound and fixed physical-velocity Hessian bound for u used in
PCT. No second spatial derivative is assumed.

Fix an integer `alpha>=max(3,Q)` before H, the native classical stage,
and p, where Q is NPP's polynomial phase-ball exponent. Put

    v=u^alpha, m=2/p, epsilon=1/(m-1)=p/(2-p),
    P=K_(p Sigma)*mu, A=K_(p Sigma)*(v^m mu), R=A/P,
    B=K_(p Sigma)*(R^(p-1)), C=v^m B,
    pi=2v^(m-1)B, w=B^(-epsilon),
    a_p=(D p^(-Q))^epsilon, h=a_p w-v.                 (G1)

The same D from NPP can be fixed on the entire declared band. NBO gives

    0<=v<=a_p w, 0<w<=1, 0<=h<=a_p<=2,
    pi<=2D p^(-Q), a_p-1<=C p[1+log(1/p)].             (G2)

We take p sufficiently small for the last bound on a_p. At u=0 set
pi=C=0; neither w nor h is removed there. All receiving values of h
remain the genuine global values in G1.

For every original even row `0<=q(z,zeta)<=b_0`, including its actual
source-selected representative, the conclusion is

    int pi(z) [L_q h(z)]_- mu(dz)
      <=(b_0/2) int pi(z) int [2h(z)-h(z+Lzeta)-h(z-Lzeta)]_+
                                      nu_sigma(dzeta)mu(dz)
      <=C_(stage,sigma) M p^(1-sigma/2)[1+log(1/p)].   (G3)

Every mark is retained. In particular, the right side tends to zero
for every fixed stable order strictly below two. This is a physical
contact estimate, not the complete DGO current. The constants may
depend on the fixed native stage, alpha, and the positive matrix and
age bands. No uniform claim over the full unbounded RTO covariance law
is made here.

## 2. The contact estimate retains low-feature weights

For every fixed `0<=s<=alpha`, the exact NBO argument strengthens to

    int_(u>0) pi u^(-s) mu(dz)<=2M,
    int_(u>0) pi |w-v| u^(-s) mu(dz)
       +int_(u>0) pi h u^(-s) mu(dz)
                         <=C_s M p[1+log(1/p)].        (G4)

Here is the small-contact proof, including its sending weights. Write
`x=pi/2`; then `v/w=x^epsilon` and

    pi |w-v| u^(-s)
              =2u^(alpha-s)|x^(1-epsilon)-x|.          (G5)

For x<=1 the right side is at most `2epsilon`, because
`x^(1-epsilon)-x<=epsilon` and `s<=alpha`. For x>=1 it is at most
`2epsilon C u^(-s) log x`. The pointwise upper bound in G2 bounds
log x by `log(D p^(-Q))` there. Moreover, for every s<=2alpha,

    int C u^(-s)dmu<=M,                               (G6)

since `k-s>=k(1-p)` for k=2alpha/p, and the same original base-posterior
Jensen inequality cancels `R^(p-1)` after backprojection. This proves
the first weighted contact bound. Finally

    pi h u^(-s)
       <=a_p pi |w-v|u^(-s)+(a_p-1)pi v u^(-s),

and `pi v=2C`; G2 and G6 prove the second. The ordinary price moment
in G4 is NBO's exact moment, which follows from
`k-alpha-s>=k(1-p)`. These are estimates with the actual old material
price. No independent noise or unweighted action replaces it.

## 3. A local Gaussian moment-generating bound

Fix an active source z, set `u_0=u(z)>0`, and choose a unit mark
direction e. Write `z+tLe` for the physical line. The fixed native
regularity gives, on `|t|<=r_0=c_stage u_0`,

    u(z+tLe)>=u_0/2,
    log v(z+tLe)>=log v(z)+t b_z-C_stage t^2/u_0^2,
    b_z=partial_(Le) log v(z).                         (G7)

The same fixed constants work for every direction. Define the ACTUAL
old Euler-output probability

    rho_z(dy)=K_(p Sigma)(y-z)R(y)^(p-1)dy/B(z),
    delta_z=log[a_p w(z)/v(z)]=log[1+h(z)/v(z)]>=0.    (G8)

The exact Gaussian translation identity is

    E_rho exp{t (Le)^T Sigma^(-1)(Y-z)/p}
      =exp{t^2 |Le|_(Sigma^(-1))^2/(2p)} B(z+tLe)/B(z).

The GLOBAL obstacle in G2 gives
`B(z+tLe)<=(a_p/v(z+tLe))^(1/epsilon)`. Substituting G7 proves

    log E_rho exp(t X/p)
       <=delta_z/epsilon+C_stage t^2/(p u_0^2),
    X=(Le)^T Sigma^(-1)(Y-z)+(2-p)b_z, |t|<=r_0.     (G9)

The centering here is a deterministic local derivative; it is not an
assertion that this is the actual conditional mean. Both signs of t
are covered by the same formula. The positive Gaussian convolution
and its finite exponential moments justify the Hessian identities
below at this fixed positive p.

We record the elementary truncated-mgf consequence explicitly. If
`log E exp(sX)<=D+A s^2` for `|s|<=s_0`, then Chernoff, with
`s=min(x/(2A),s_0/2)`, gives

    P(|X|>=x)<=min(1,2 exp[D-c min(x^2/A,s_0 x)]).

Integrating the distribution function, splitting above a fixed multiple
of `sqrt(A(D+1))+(D+1)/s_0`, yields

    E X^2<=C[A(D+1)+(D+1)^2/s_0^2].                  (G10)

This retains the linear-tail term; an unrestricted sub-Gaussian claim
would not follow from G9. Apply it with
`D=delta_z/epsilon`, `A=C_stage p/u_0^2`, and
`s_0=c_stage u_0/p`. Since epsilon is comparable to p,

    Var_rho((Le)^T Sigma^(-1)(Y-z))
       <=E_rho X^2
       <=C_stage u_0^(-2)
                         [(delta_z+p)+(delta_z+p)^2]. (G11)

No source moment of Y, or posterior replacement, has been used.

## 4. Two-sided physical Hessian bounds with the gap retained

Gaussian differentiation gives exactly

    partial_(Le)^2 log w
      =epsilon |Le|_(Sigma^(-1))^2/p
          -epsilon Var_rho((Le)^T Sigma^(-1)(Y-z))/p^2.

Consequently G11 bounds the negative Hessian of w by

    partial_(Le)^2 w
      >=-C_stage w u_0^(-2)
                         [(delta_z+p)+(delta_z+p)^2]/p. (G12)

The squared first-derivative term in `w''=w[(log w)''+(log w)'^2]`
is favorable and was dropped. Crucially, the factor w cancels the
apparent inverse-feature loss. Since `a_p w=v+h` and
`delta_z=log(1+h/v)`, elementary scalar inequalities give

    w delta_z(1+delta_z)
           <=C h(1+delta_z)^2,
    delta_z<=log(2/v)<=C_alpha[1+|log u_0|].           (G13)

For example `(1+x)log(1+x)<=x[1+log(1+x)]` proves the first
inequality after also multiplying by `1+log(1+x)`. Terms containing
p in G12 are bounded using w<=1 and the last line of G13. Subtract
the fixed bounded physical Hessian of v, and enlarge a fixed constant.
We obtain, as a matrix inequality in physical mark coordinates,

    D_L^2 h(z)>=-K(u_0)[h(z)+p] I/p,
    K(u)=C_stage u^(-2)[1+|log u|]^2.                 (G14)

The opposite inequality already follows by the local PCT argument:
`D^2 log w<=Sigma^(-1)/(2-p)`, the global obstacle gives a lower
bound for log w on the u-positive ball, and the two-sided secant test
gives `|D_L log w|<=C(1+|log u|)/u`. Therefore, after increasing
the SAME K if necessary,

    D_L^2 h(z)<=K(u_0)I.                              (G15)

All constants are uniform for neighboring sources in a sufficiently
small ball of radius `c_stage u_0`, since their u values are comparable.
Only physical second derivatives have been taken.

## 5. The complete paired stable integral

Set `a=h(z)` and `K_0=K(u_0)`. Enlarge K_0 to dominate the reciprocal
square of the preceding local radius. Because h is nonnegative and at
most two, its upper Hessian bound and the usual quadratic support test
give

    |D_L h(z)|^2<=C K_0 a.                            (G16)

Indeed evaluate the upper support at distance comparable to
`sqrt(a/K_0)` opposite the gradient; the chosen local radius contains
that point. The statement at a=0 follows by continuity. Along a
sufficiently short physical segment, G15--G16 consequently give

    h(z+tLe)<=2a+C K_0 t^2.                           (G17)

Choose `ell=c_stage sqrt(p/K_0)`. Since K_0 dominates u_0^(-2),
this lies inside the same positive-feature ball. On every segment
of length at most ell, G17 gives `h+p<=C(a+p)`. Applying G14 on
that segment and integrating its Hessian with the triangular kernel
proves

    [2h(z)-h(z+Lzeta)-h(z-Lzeta)]_+
       <=C K_0(a+p)|zeta|^2/p,       |zeta|<=ell.     (G18)

For all remaining marks global nonnegativity gives the independent
bound `2a`. This uses the true receivers even outside the native cap
support. The two radial integrals now yield, with beta=sigma/2,

    int [2h(z)-h(z+Lzeta)-h(z-Lzeta)]_+ nu_sigma(dzeta)
       <=C_(stage,sigma) K_0^beta p^(-beta)(a+p).     (G19)

The small-mark integral has the finite factor `1/(2-sigma)`, and the
large-mark integral has `1/sigma`. Thus every fixed order strictly
between zero and two is covered. There is no linear small-mark bound
whose integral would force sigma<1.

Choose once and for all `s` with `sigma<s<alpha`. Then

    K(u)^beta<=C_(stage,alpha,sigma) u^(-s), 0<u<=1.

Multiplying G19 by pi and integrating, the weighted contact and
ordinary price moments in G4 give

    int pi K(u)^beta h dmu<=C M p[1+log(1/p)],
    int pi K(u)^beta dmu<=C M.

This is exactly G3. Inactive sources have pi=0; all receiving inactive
points were retained in G18--G19. Boundedness and physical C^2
regularity of h also make its paired stable generator literal at
each active fixed-stage source. Approximation by common annuli and
Tonelli for the displayed nonnegative bounds give the same conclusion
for the allowed stage representatives.

## 6. What this estimate does and does not transfer

G3 says that the physical contact comparison

    a_p int pi L_q w dmu
         >=int pi L_q v dmu
                   -C M p^(1-sigma/2)[1+log(1/p)]

holds on the SAME actual law with the SAME old Euler price. Its proof
does not require q to be source-feasible, only that it is even and
bounded above. It therefore also applies as an instantaneous physical
comparison to a posterior-averaged row in the same box; it does not
make that posterior row feasible for the material equation.

The estimate neither controls `Yh`, differentiates the small contact
integral, nor identifies the law/covariance derivative of w with the
old decision's optimized copy. It spends no BRH joint floor, true
receiver Bregman, J_v source reserve, or retained power-chain birth.
Those resources remain available once a complete source/copy transfer
is proved. The unrestricted regularity theorem remains open.
