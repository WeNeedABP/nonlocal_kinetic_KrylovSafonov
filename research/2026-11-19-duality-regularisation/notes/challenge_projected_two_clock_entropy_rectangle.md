# A projected two-clock entropy rectangle and its exact coefficient-current debt

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: exact auxiliary identities and a conditional spatial-entropy reduction. The coefficient-current estimate needed to close the rectangle is not proved. This note does not assert phase occupation absolute continuity.

## P1. Antecedents and conventions

The actual Stein dilation and graph-completed clock are inherited from `research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`, blob `ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4`, and `research/legacy-root/notes/2026-10-26/actual_graph_completed_clock_lift_20261026.md`, blob `9e69ce2157cc3677fbb8d8bc6279f5c324a11623`. Both were read completely.

The triangular operational Gaussian, full future Gramian negative moments, and critical Palm leverage are already in `research/legacy-root/notes/2026-10-25b/two_clock_gaussian_smoothing_20261025b.md`, blob `861db9db54b33cb30c83610f8904eae8525c6709`. The projected covariance and its exact leverage are also PHR1–4 in `research/2026-10-30-second-window/clock_projected_hardy_and_telescope_obstruction.md`, blob `82d33dfdfc3066e424927c2e79c8fabc19fcc841`.

I also read the complete actual reference rectangles ABR, blob `169f41f65ca49f716217f53082e16bb48071d6ca`, and GPR, blob `53b8c608caf290997ef2c9a88bc6c4e887d87ae3`, and their audit `bfabf01bcde0c6508d89c97aecf48d731bc96f53`, all in the same second-window directory. ABR/GPR already pay the coefficient rectangle at quadratic order about the constant-row law, using actual mixing or Gaussian rotation. Their nonlinear transfer is open. The future covariance below is not a new construction. The purpose here is to give its projected background-entropy equation, its physical trace, and the precise signed current created by changing projection.

Condition on a complete stable clock, with index alpha=sigma/2. Write t=t(u) for graph-completed physical time, a(u) for its noise indicator and b(u)=t'(u) for its transport indicator. Thus a,b are deterministic after conditioning, take values zero or one, and a+b=1 almost everywhere. The conditional law mu_u has mass M and solves

    partial_u mu + b v.grad_x mu = a D_v^2:(A_u mu),
    ell I <= A_u <= L I.                                  (P1)

The factor-two convention is that its continuous velocity covariance is 2a A_u du. The Stein bridge constants are rescaled accordingly. The physical occupation carrier is exactly b(u)du=dt. The label A_u may contain the actual past and current revealed bridge; conditional expectation gives the displayed coefficient measure. It is not differentiated in u in this note.

All entropy/current calculations below are first asserted for smooth rapidly decaying finite laws, with the displayed first and second velocity currents finite. The identities extend at fixed positive observation variance by the usual integrable-current approximation. No extension to arbitrary initial velocity tails or a stopped-law limiting theorem is silently assumed for P12–15.

Let G_h denote the spatial heat kernel, so partial_h G_h=Delta G_h and its covariance is 2hI. Let eta(z)=(1+z)log(1+z)-z for z>=0. Unlike ordinary entropy, eta(p) is nonnegative and integrable for bounded finite p.

## P2. Independent observation parameters

For r>=0 and h>0 set

    p(u,r,h)=G_h * (X+rV)_# mu_u,
    n(u,r,h)=G_h * (X+rV)_#(A_u mu_u),
    B=n/p,    ell I<=B<=L I.                              (P2)

Testing P1 by phi(X+rV) gives exactly

    (partial_u-b partial_r)p = a r^2 D_y^2:n              (P3)

when h is held fixed. No phase density is used. For H=integral eta(p), I=integral |grad p|^2/(1+p), and J=integral p|grad B|^2, integration by parts and Young give

    (partial_u-b partial_r)H + c_ell a r^2 I
                                             <=C_ell a r^2 J. (P4)

Indeed grad n=B grad p+p grad B; the bad term is bounded using p^2/(1+p)<=p. Each matrix component is summed in the Frobenius norm.

At fixed u,r the heat parameter is passive for both p and n. Consequently

    partial_h integral p|B|^2 = -2 integral p|grad B|^2.    (P5)

This alone does not pay the r rectangle: the entropy trace of interest is at r=0 and h=0, while P5 varies an independent observation parameter. On the naive diagonal h=kappa r^2, the chain rule adds -2kappa b r Delta p to P3. Its entropy contribution is +2kappa b r I, with the adverse sign. It is not a free regularization error.

## P3. Future spatial clock covariance has the correct characteristic sign

Fix a clock realization on a sufficiently long physical interval. At operational u let rho(u) be the remaining length of its current noise interval (zero on the transport set). For r>0 define

    Hc(u,r)=c [rho(u) r^2
                +integral_(0,r] (r-s)^2 dS_(t(u)+s)],
    0<c<=ell/2.                                          (P6)

The current atom is excluded from the future integral and represented by its remaining length rho. Equivalently,

    Hc(u,r)=c integral_(u, U(t(u)+r))
                    (t(u)+r-t(v))^2 a(v)dv,              (P7)

where U is either completed endpoint of the last physical atom; its zero terminal weight makes that choice irrelevant. This formulation includes passage into and out of each inserted interval without a reset. Along D=partial_u-b partial_r, the physical target t(u)+r is fixed. Therefore

    D Hc=-c a r^2.                                        (P8)

On a noise interval this is just rho'=-1. On the transport set it follows by differentiating the common target. The two descriptions agree continuously at interval boundaries. Formula P7 proves the identity in the absolutely continuous/distributional sense as well.

Use P2 at h=Hc(u,r). Then

    D p = a r^2 D_y^2:((B-cI)p),
    (ell-c)I <= B-cI <=(L-c)I.                            (P9)

Thus the exact spatial observation has a bounded elliptic coefficient relative to its own mass. There is no Bessel mass substitution and no adverse transport-variance term. Hc is strictly positive for r>0 on a stable clock almost surely.

## P4. The spatial fine face and the exact conditional gate

At r in [r0,R] and u in [u0,u1], P9 gives

    integral_(r0)^R [H(u1,r)-H(u0,r)]dr
      +integral_(u0)^(u1) b(u)[H(u,r0)-H(u,R)]du
      +c1 integral integral a r^2 I du dr
        <=C1 integral integral a r^2 J du dr.             (P10)

Here H is the background entropy of the P9 density. This identity retains the bdu face, which is the original physical time measure. A bound on the right side uniform in r0, together with the literal initial/coarse faces and any actual signed sources, would therefore bound

    E integral b(u) H(p(u,r0))du                         (P11)

uniformly as r0 decreases to zero. Since rV tends to zero pointwise and Hc(u,r) tends to zero, the observed measures converge narrowly to the original spatial measures. A uniform background-entropy bound supplies uniform integrability and hence spatial occupation absolute continuity with an LlogL bound on bounded sets. This conclusion concerns spatial occupation only; it is compatible with the inherited purely singular full phase occupations.

For a finite mass, an initial/coarse observed entropy is bounded by M log(1+M(4pi Hc)^(-d/2)). The stable negative covariance moments inherited from PHR/TCG control the corresponding logarithms on finite parameter strips and their initial r integral. This does not by itself pay an added signed source or the right side of P10. The present note does not assert a fully source-compatible version of P11.

## P5. Changing projection creates a signed coefficient/velocity covariance

Fix u, so that the original coefficient label A_u and prior mu_u are fixed. The r derivative changes both the observation X+rV and its variance. Write

    j=p E[V|Y],     j_A=p E[A_u V|Y],
    Y=X+rV+sqrt(2Hc)G.

Then exactly

    p_r=-div j + (Hc)_r Delta p,
    n_r=-div j_A + (Hc)_r Delta n.                        (P12)

For the bounded coefficient potential Vcal(r)=integral p|B|^2 this gives

    Vcal_r=-2(Hc)_r J
             +2 integral p Cov(A_u,V|Y):grad B.           (P13)

To verify the current part, differentiate |n|^2/p, integrate the n current against 2B and the p current against -|B|^2, and combine them as 2(j_A-Bj):grad B. The heat part is P5. Each entry of A is treated as a scalar label; Cov(A,V) is the resulting three-index tensor.

In particular it is incorrect to apply the passive-heat identity P5 with r in place of h. P13 retains the exact obstruction without asking for a derivative of A_u along its physical history.

With Ccal=integral p|Cov(A_u,V|Y)|^2 and W=r^2/(Hc)_r, Young yields

    a r^2 J <= -a W Vcal_r
                    +a r^2 Ccal/(Hc)_r^2.               (P14)

After integrating in r,

    integral a r^2 J dr
       <=-a[W Vcal]_(r0)^R
          +a integral W_r Vcal dr
          +a integral r^2 Ccal/(Hc)_r^2 dr.              (P15)

This is a genuine signed integration-by-parts formula. The positive part of W_r and the conditional covariance term have not been paid.

The exact derivatives are

    (Hc)_r=2c[r rho+integral_(0,r](r-s)dS_(t+s)],
    (Hc)_(rr)=2c[rho+S_(t+r)-S_t] almost everywhere,
    W_r=2r/(Hc)_r-r^2(Hc)_(rr)/(Hc)_r^2.                 (P16)

Since (Hc)_r<=r(Hc)_(rr), W_r<=W/r, but its sign is not fixed. At a fixed noise-interior u, W tends to zero as r tends to zero. That pointwise observation cannot justify removing its clock-averaged fine face.

## P6. The scale debts persist after Palm averaging

Write (Hc)_r=2cr[rho+Rtilde_r], where

    Rtilde_r=integral_(0,r](1-s/r)dS_(t+s).

It is a positive stable variable with scale r^(1/alpha). The exact current-atom identity is

    integral nu(dq) integral_0^q f(rho)drho
                         =(c_nu/alpha) integral_0^infinity rho^(-alpha)f(rho)drho.

Consequently the expectation of integral_noise W du per unit physical time is structural and of order one, not o(1). The crude positive derivative bound W_r<=W/r therefore costs C/r after clock averaging. It is the same critical logarithmic measure seen in PHR4.

Worse, if Ccal is merely bounded by a fixed velocity second moment, the Palm average of r^2/(Hc)_r^2 is proportional to E Rtilde_r^(-1-alpha), hence has order r^(-1-1/alpha). Such a moment bound alone cannot close P15. At the natural truncated velocity scale, the extra factor r^(1/alpha) improves this only to the critical 1/r clock. A cancellation involving the actual conditional covariance, rather than a generic estimate by all of Var(V|Y), is needed.

PHR supplies a frozen-prior counterexample to an unrestricted label rectangle even with genuine uniformly elliptic Gaussian-clock rows. ABR/GPR show that actual constant-row evolution repairs it at quadratic order, by mixing/rotation across r. Neither result permits dropping the last term of P13 for the actual finite-contrast law.

## P7. Two useful checks on other regularization parameters

First, the operational triangular smoother has an elementary noise-interior sector. If the remaining current noise interval is rho and 0<h<rho, its projected shear is zero and its Fourier exponent is (c h/2)|eta_v|^2. Its covariance is ch I in velocity, and partial_h is (c/2)Delta_v. The physical-minus-auxiliary entropy therefore pays the vertical coefficient Fisher on that sector when c is small relative to ell. The boundary h=rho(u), with rho'=-1, is characteristic for partial_u-partial_h. However a characteristic ending at a later physical trace point has h equal to all its remaining operational time, which exceeds rho throughout every earlier noise interval. The easy sector does not control the required physical face.

Second, keep any positive definite Gaussian covariance Q fixed after conditioning, including one correlated with the bounded coefficient label and prior, and vary only an independent amplitude theta. For p_theta=G_(theta Q)*mu, n_theta=G_(theta Q)*(A mu), B_theta=n_theta/p_theta, with G_(theta Q) now denoting covariance theta Q, one has

    d/dtheta integral p_theta|B_theta|^2
                     =-integral p_theta|grad B_theta|_Q^2. (P17)

Thus a vertical derivative is paid after theta integration with the literal leverage e_v^T Q^(-1)e_v. One must keep that leverage inside the conditional clock expectation. With a full future kinetic Gramian it reduces to the inherited Palm C/h estimate, not an integrable clock. This valid extra-parameter identity does not authorize a diagonal amplitude choice or repair the bdu trace automatically.

## P8. Next exact obligation

The first unpaid quantity in the projected local approach is the signed covariance term in P13 (equivalently a nonlinear actual-law coefficient rectangle in P10). A useful next calculation must exploit the Stein bridge, chronological evolution, or a bounded posterior functional to cancel or improve that term. Replacing the actual law by a Gaussian reference, differentiating A along u, discarding the physical carrier bdu, or calling the Palm logarithm harmless would change the problem.
