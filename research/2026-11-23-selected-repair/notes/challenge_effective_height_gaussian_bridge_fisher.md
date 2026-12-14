# Effective height, an all-mean Gaussian commutator, and its Fisher bridge

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **GBF37**.
Status: exact same-prior constant-floor identities and a proved analytic
Gaussian Fisher ledger. The nonlinear stable coercivity and the selected
rough-row comparison remain open.

## 1. Sources, shared derivation, and scope

Read PJB37, exact `9e6ca541c5405f4faa8a78d8ba0c87ffe84b59e1`,
with audit `8065e3180dd401802d07fc6f751b1baa73341a6e`; RFL37 v2,
exact `2f0a36352b2ee34a4eaaac2ff5a16298b63aa257`, with audit
`499dd302c3f638b0bd07a35ee587777856ead0ec`; LCP37, exact
`a2e3c5c89d39451b0cd822ef9924c5cdfd30816e`, with audit
`612349b9505415a011b59265dcf83e711ced410a`; and DGI37,
exact `332f359e6954bc7e5f8a635f168da36dcbecfbbf`, with audit
`319abc5b9ed85fb877ac8f9a1a01f18ec5c65ecd`. The preceding SNM37
is `19eaa62a448ff388414a736eff1d1e62d92aecd1`; NRV37 is
`7ed27f2e7e1db3c8b4315f3900cddc17acdead24`.

The squared-norm transform was independently recognized in parallel
by this author and `/root/repository_history`. That agent supplied
the output Young/perspective-Jensen decomposition and its Gaussian
commutator representation in messages. This author checked those
identities, absorbed the intrinsic floor into the effective height,
and derived the Fisher bridge below. The other agent independently
confirmed the bridge derivative. This is shared mathematical input,
not an independent audit of the complete present source.

All data below are at ONE actual calendar slice, with ONE original
prior and its exact Gaussian observation. The parameter s used in
the Gaussian interpolation is analytic interpolation time. It is not
calendar time, a new particle law, or a posterior-resampled history.

## 2. Absorb both the original fixed power and the intrinsic floor

Fix c>=2, 0<p<=1/4, k=c/p, and e>0. Write

    alpha=(c-p)/(1-p), m=2/p,
    Z(u)=(u^k+e)^(p/2), f=v^(alpha/2).

Here u in [0,1] is an ORIGINAL cap field and v is its entropy
decision. The symbol f denotes the transformed output decision,
not an original native height. The original PJB loss is exactly

    ell_e(u,v)=F_p(Z(u),f)-e^p,
    F_p(Z,f)=p Z^m f^(2-m)+(1-p)f^2.                     (G1)

This removes c and e from the nonlinear core, without changing the
original source, field, receiver, objective, or selector. In particular
the native source/baseline price is still O(c/H), not O(1/H) uniformly
in c.

The change u->Z is convex. Direct differentiation gives

    Z''(u)=(kp/2)u^(k-2)(u^k+e)^(p/2-2)
                 *[(kp/2-1)u^k+(k-1)e]>=0.              (G2)

The continuous one-sided extension at u=0 is understood. Also F_p
is jointly convex. For its monomial Z^m f^(2-m), the Hessian has
positive diagonal entries and determinant

    m(m-2)Z^(2m-2)f^(2-2m)>0.

The remaining quadratic term is convex. At e=exp(-L_0/p), both
Z and the actual f lie between exp(-L_0/2) and (1+e)^(p/2).
This bounded range does not bound every m-th power of their ratios.

Let K=K_Gamma be the centered Gaussian with positive covariance
Gamma, let mu be the original finite source measure, and put

    P=K mu, nu=Z^m mu=(u^k+e)mu,
    f(y)^m=(K nu)(y)/P(y).                               (G3)

Thus the observed value for this slot is int P f^2-e^p mu(1).
The measure nu is an analytic weighting of the SAME source. It is
not the physical law and is never substituted for that law.

## 3. Original physical completion and literal copy

For a differentiable function H, use its finite Bregman
`D_H(x',x)=H(x')-H(x)-DH(x).(x'-x)`.
The exact chain-rule expansion is

    D_ell((u',v'),(u,v))
      =D_F((Z',f'),(Z,f))+F_Z D_Z(u',u)
                                +F_f D_(v^(alpha/2))(v',v). (G4)

The first additional term is nonnegative by G2 and F_Z>=0. The
last term has no sourcewise sign. At the original output optimum,
however,

    E_(pi_y) F_f(Z,f(y))=0,
    pi_y(dz)=K(y-z)mu(dz)/P(y).                          (G5)

Consequently, for the constant physical floor a_floor, integrating
G4 against the SAME mu(dz)K(y-z)dy cancels its last term: the
receiving decision is f(y+Lw), independent of the hidden source
given y,w. On a finite physical annulus the original completed
floor is therefore at least

    a_floor int nu_sigma(dw) int mu(dz)K(y-z)dy
          D_F((Z(u(z+Lw)),f(y+Lw)),(Z(u(z)),f(y))).       (G6)

Every actual receiver, including mean-changing branches, is retained
in G6. No individual cap was enlarged in the original identity.
The scalar source coefficient has not changed: F_Z Z'(u) equals
`kp u^(k-1) f^(2-m)`, the original coefficient `k u^(k-1)T_i`
with `T_i=p f^(2-m)`.

A source-dependent residual row does not have the cancellation G5
after row weighting. G6 isolates only the allocated constant floor.
Its additional convex source remainder must not be spent twice.

For a literal covariance increment K_b=K*G_b, the height is frozen.
The same cancellation, now with the ACTUAL new optimal decision f_b,
gives the exact full-copy formula

    N_e(K_b)-N_e(K)
      =int mu(dz)K(y-z)dy G_b(dh)
                 D_F((Z(u(z)),f_b(y+h)),(Z(u(z)),f(y))).  (G7)

The receiving decision is not refitted to an auxiliary prior. The
entire adaptation is already in G7, once. This identity can be
integrated against the literal capped copy measure, or differentiated
for DGI's local deterministic covariance removal.

## 4. A constant conditional Fisher metric

Directly from G1,

    F_f=2(1-p)f[1-Z^m/f^m],
    F_ff=2(1-p)[1+(m-1)Z^m/f^m].                         (G8)

The original posterior G3 gives the EXACT conditional identity

    E_(pi_y)F_ff=2m(1-p)=2(m-2)=4(1-p)/p.                (G9)

This is a conditional identity, not an individual-source Hessian
identity. Accordingly the actual covariance Fisher in directions L is

    V_L=2(m-2) int P |L^T grad f|^2.                     (G10)

This equals the usual intrinsic-floor expression
`p(1-p)int P R^p|L^T grad log R|^2`, where R=a/P+e.
LCP's actual weighted Gaussian-noise estimate makes G10 finite at
every fixed positive covariance and fixed p,e, for finite mu.

The global inequality D_F>=(1-p)(f'-f)^2 alone loses an order-p
fraction of G9. The retained Gaussian fluctuation is the issue below.

## 5. Relax the receiving height only after integrating the same kernel

For an oriented physical shift h=Lw, define

    f_h(y)=f(y+h), a(y)=f(y)^(2-m), b(y)=f_h(y)^(2-m),
    B=K a, C_w=K b,
    q=m/(m-1)=2/(2-p), gamma=2-q=(m-2)/(m-1),
    I=int P f^2, I_w=int P f_h^2.

At each source and mark, minimize the already output-integrated G6
over a nonnegative receiving Z'. Its minimizer is

    Z'=Z(B/C_w)^(1/(m-1)).

The actual receiver range can only increase that minimum. The exact
relaxed oriented current is

    Bcal_w=I+(1-p)I_w-(2-p)Ccal_w,
    Ccal_w=int nu(dz) B(z)^q C_w(z)^(1-q).               (G11)

Thus the original constant floor is at least the stable integral of
G11 times a_floor. To verify the complete cancellation, the colored
minimum before source integration is
`(2-p)Z^m[B-B^q C_w^(1-q)]`; the quadratic base contributes
`(1-p)K(f_h^2-f^2)`. G3 gives `int Z^m B dmu=I`.
These are combined finite expressions, not a subtraction of separately
infinite positive Euler currents.

Convex-perspective Jensen gives

    J_w(z)=K(a^q b^(1-q))(z)-B(z)^q C_w(z)^(1-q)>=0,
    Jcal_w=int J_w dnu.                                 (G12)

The exact source/output relation G3 yields

    int nu K(a^q b^(1-q))=int P f^q f_h^gamma.

Consequently G11 has the NONNEGATIVE exact decomposition

    Bcal_w=Ycal_w+(2-p)Jcal_w,
    Ycal_w=int P[f^2+(1-p)f_h^2-(2-p)f^q f_h^gamma]
              >=(1-p)int P(f-f_h)^2.                    (G13)

For the last inequality subtract the displayed square, divide by
f_h^2, and apply weighted arithmetic-geometric mean to
`p t^2+2(1-p)t >=(2-p)t^(2/(2-p))`.

This includes all mean branches in the RELAXED constant-row problem,
including the effective intrinsic floor. The restriction to a common
source-independent row is substantive. Moreover, G11 can be weaker
than the actual capped completion, so failure of an estimate for G11
would not refute a stronger true-receiver estimate.

## 6. Exact analytic Gaussian representation of the commutator

For s in [0,1], put

    a_s=K_(s Gamma)a, b_s=K_(s Gamma)b=a_s(.+h),
    A_s=K_((1-s)Gamma)nu, rho_s=A_s a_s.                 (G14)

Endpoint convolutions with zero covariance have their usual meaning.
With the heat generator `(1/2)Gamma:D^2`, differentiating
`K_((1-s)Gamma)(a_s^q b_s^(1-q))` gives the exact positive identity

    Jcal_w=(q(q-1)/2) int_0^1 int
        A_s a_s^q b_s^(1-q)
          |Gamma^(1/2)grad log(a_s/b_s)|^2 dy ds.         (G15)

This follows because the Hessian of the perspective produces
`q(q-1)a_s^q b_s^(1-q)` times the square of the difference of
the two log-gradients. No tilted marginal is declared Gaussian.

At h=0 the weight in G15 is exactly rho_s. It has conserved mass

    int rho_s=I,
    rho_0=P f^2,
    rho_1(dz)=B(z)nu(dz).                               (G16)

There is also an honest conditional Gaussian representation: under
the finite joint measure `nu(dz)a(y)K_Gamma(y-z)dy`, the intermediate
position x has mean `s z+(1-s)y` and covariance `s(1-s)Gamma`.
Integrating its Brownian-bridge Gaussian gives rho_s. The endpoints
alter the mixing law; this statement does not make the marginal
rho_s Gaussian, nor turn the interpolation into physical history.

## 7. A monotone Fisher ledger along the same bridge

Define, for 0<s<1,

    Fcal_L(s)=int rho_s |L^T grad log a_s|^2.              (G17)

Then the exact derivative is

    Fcal_L'(s)=-int rho_s
                  ||Gamma^(1/2)D^2 log a_s L||_HS^2.     (G18)

For a direct proof, A_s solves the backward heat equation and a_s
the forward heat equation. Writing g=log a_s gives

    (partial_s-(1/2)Gamma:D^2-Gamma grad g . grad)
                       |L^T grad g|^2
          =-||Gamma^(1/2)D^2 g L||_HS^2.

When this is integrated against A_s a_s, the backward/forward
derivatives cancel EVERY derivative of A_s. There is no omitted
gradient of the source density. Cutoffs justify integration by parts
on compact interpolation subintervals; a_s is bounded above and
below and all its derivatives are bounded there, while A_s and its
derivatives have integrable Gaussian convolution bounds.

The exact endpoint formulas are

    Fcal_L(0)=(m-2)^2 int P |L^T grad f|^2,
    Fcal_L(1)=int nu(dz)B(z)|L^T grad log B(z)|^2,
    V_L=[2/(m-2)]Fcal_L(0).                             (G19)

For rigor at s=0, score Jensen gives

    |L^T grad a_s|^2/a_s
          <=K_(s Gamma)(|L^T grad a|^2/a).

Integration against A_s and the semigroup property show
Fcal_L(s)<=Fcal_L(0). Local smooth convergence and Fatou give
the reverse lower limit, hence convergence to the first formula in
G19. Its finiteness follows from G10. At s=1, Gaussian smoothing
for s>=1/2 bounds the relevant derivatives uniformly and a_s stays
uniformly positive. The test `a_s|L^T grad log a_s|^2` converges
uniformly to its s=1 value, and A_s converges weakly to nu. No
moment of the source position is needed. Thus the second endpoint
formula also follows.

Integrating G18 on compact subintervals and passing monotonically
to the nonnegative dissipation gives

    Fcal_L(0)-Fcal_L(1)
      =int_0^1 int rho_s
                   ||Gamma^(1/2)D^2 log a_s L||_HS^2.    (G20)

The initial bridge Fisher is therefore EXACTLY the actual local copy
Fisher after its stated factor. Its final value is an explicit
backprojected score with its original weight B nu. Both must be kept.

## 8. What is still needed

For DGI's isotropic physical covariance geometry
`L^T Gamma^(-1)L=kappa^2 I`, a sufficient constant-floor statement
would be a uniform nonlinear estimate of the form

    int nu_sigma(dw)[Ycal_w+(2-p)Jcal_w]
           >=C p^(sigma/2)kappa^(sigma-2)V_L.             (G21)

Neither G13 nor G18 proves G21. G15 involves finite shifted
log-gradient differences and a shift-dependent perspective weight;
G20 involves its unshifted Hessian square. Passing from them to G21
requires a genuine quantitative argument, including the endpoint
Fcal_L(1). A Gaussian inequality for an unweighted fiber, or a bound
for the mass I alone, does not supply that argument automatically.

All proved identities above hold at fixed p,e>0 and positive Gamma.
The e=0 positive-slot identities follow where the integrals are
finite, or by explicitly justified approximation; no uniform e->0
claim is needed here. The two-slot objective is obtained by summing
the identities. The original rough residual row, curvature allowance,
signed selected material price, actual-law construction, native
endpoints, and legal parameter order remain separate obligations.
This note proves no one-step oscillation or regularity theorem.
