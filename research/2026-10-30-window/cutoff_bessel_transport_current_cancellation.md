# The Bessel potential preserves a monokinetic transport current

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: exact transport identities and an explicit shortcut obstruction.
The potential itself does not create independent kinetic directions.

Source: BPF,
cutoff_bessel_positive_flux_all_orders_one_dimension.md,
6a04cab282c340606aadbfe40dd8c7d935293a06, independently reconstructed
in scalar_audit_bessel_positive_flux.md and
root_common_field_and_bessel_flux_audit.md.

## BCT1. The exact smoothed transport current

Write J=J_(a,R), a=2-sigma, and suppose

    (partial_t+v partial_x)mu=partial_vv Q+F

in distributions. Set rho=J*_v mu. The exact velocity-convolved
equation is

    partial_t rho+partial_x j
                              =partial_vv(J*_v Q)+J*_v F,
    j=J*_v(v mu).                                      (BCT1.1)

It is not obtained by replacing j with v rho. The exact discrepancy is

    v rho-j = [z j_(a,R)(z)]*_v mu.                    (BCT1.2)

All these expressions are locally well defined for a finite mu.
In particular the exponentially decreasing Bessel kernel times
|z| is bounded at infinity and locally integrable. No unbounded
first velocity moment is needed for the local convolution formula.

If the original finite velocity measure on a fixed spacetime fibre
is concentrated at a single b, then

    mu(dv)=m delta_b(dv),
    rho(v)=m j_(a,R)(v-b)>0 for almost every v,
    j(v)=b rho(v).                                     (BCT1.3)

Thus the conditional transport speed of the positive smoothed
velocity density is b, not its displayed coordinate v. After
integrating against ANY bounded compactly supported velocity test
psi, its temporal/spatial current vector is

    integral psi(v)(rho(v),j(v))dv
                      =m integral psi(v)j_(a,R)(v-b)dv (1,b). (BCT1.4)

Every such current has the SAME direction (1,b). In particular the
full velocity support of rho does not supply independent transport
directions for an Alberti/rank or local kinetic entropy argument.

This is an algebraic fibre example, not an assertion that a globally
monokinetic measure solves BPF's finite-source equation. That latter
assertion would require the actual dynamics and is not made.

## BCT2. Where the missing direction went

With the Fourier convention exp[-i(xi x+eta v)],

    J (partial_t+v partial_x) J^(-1)
       =partial_t+v partial_x
          +a R^2 partial_v(1-R^2 partial_vv)^(-1)partial_x.

The last operator has multiplier

    -a R^2 xi eta/(1+R^2 eta^2).

On the fibre in (BCT1.3), it corrects the apparent v-dependent
transport to the common speed b. Its high-frequency order is the
same kinetic order sigma as the original diffusion. Dropping it
would create an artificial bracket and an unsupported spatial
smoothing conclusion.

A potential along the commuting field
D_t=partial_v+(t-t0)partial_x does remove this commutator, but the
positive original jump flux is vertical in (x,v), whereas the new
potential is tilted. A phase point mass makes their supports
different lines. It also changes x and hence does not preserve
the multiplication identity for an arbitrary spatial bit.

## BCT3. A useful exact remainder: conjugated diffusion is scalar-positive

The issue above is specifically the modified transport, not a loss
of positivity of the conjugated scalar diffusion. This can be checked
directly. Put p=sigma/2 and

    psi_p(x)=x(1+x)^(p-1),                  x>=0.

Its derivative is

    psi_p'(x)=p(1+x)^(p-1)+(1-p)(1+x)^(p-2),

and integration of the elementary Laplace representations gives

    psi_p(x)=integral_0^infinity (1-exp(-sx)) ell_p(s)ds,
    ell_p(s)=exp(-s)[p s^(-1-p)+s^(-p)]/Gamma(1-p).     (BCT3.1)

The measure ell_p(s)ds is positive and has the necessary integrable
first moment near zero. Let g_s be the one-dimensional Gaussian
density of variance 2s. Then

    B_p(w)=integral_0^infinity g_s(w)ell_p(s)ds >0       (BCT3.2)

is a symmetric jump kernel, since Tonelli gives

    integral (1-cos(eta w))B_p(w)dw=psi_p(eta^2).

The small-mark behavior is comparable to |w|^(-1-sigma).
For example the term p exp(-s)s^(-1-p), integrated over
s in [w^2,2w^2], gives the lower bound at |w|<=1.
The upper bound follows by the substitution s=w^2 u in that
term and direct Gaussian integration; the second term is less
singular. The large-mark mass is finite, as follows already from
the Levy integrability in (BCT3.1).

Define the translation-invariant symmetric operator B_R with Fourier
multiplier -R^(-sigma)psi_p(R^2 eta^2). Its kernel is

    R^(-1-sigma) B_p(w/R).

Then

    partial_vv J_(a,R)=R^(sigma-2) B_R.                (BCT3.3)

For BPF's Q_R=A_R rho_R, put a_R=R^(sigma-2)A_R. Its bounds are
uniform positive structural constants. The conjugated equation is

    [partial_t+v partial_x
         +a R^2 partial_v(1-R^2 partial_vv)^(-1)partial_x]rho_R

                         =B_R(a_R rho_R)+J_(a,R)F_R.  (BCT3.4)

The right side has a SINGLE scalar coefficient multiplying rho_R
before a fixed positive symmetric jump operator. This is a genuine
simplification of the coefficient flux. It does not remove the
critical extra transport on the left. A local finite-factor entropy
theorem that assumes the ordinary kinetic transport therefore cannot
be invoked directly.

## BCT4. The next non-generic input

The preserved source of possible rigidity is the original sharp
field, not the artificial velocity density of rho_R. NCF provides
one common continuous state row, a continuous field with both exact
anchors and sharp modulus, and globally paid source/curvature/energy.
Those data might control the modified-transport contribution in
(BCT3.4), or a fresh-source estimate could prevent the conditional
transport current from becoming effectively monokinetic.

Neither statement follows from positivity of rho_R or boundedness
of a_R alone. The exact current (BCT1.1), the fractional-mass relation,
and the common-tag source identities must all remain in such an
argument.
