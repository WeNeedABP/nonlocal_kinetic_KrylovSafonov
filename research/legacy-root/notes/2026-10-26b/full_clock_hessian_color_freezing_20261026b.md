# Full-clock Hessian and diffusion currents admit actual color freezing

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: auxiliary theorem with complete written proof, self-checked; independent review requested.

A Gaussian bilinear estimate makes a replacement that SCB alone did not
justify: the TRUE terminal-martingale solution color can be replaced by
its attached pre-jump solution color in the actual covariance/Hessian
current itself. The error is C sqrt(H T E), including ALL current clock
sizes and ALL auxiliary horizons 0<h<H. The favorable diffusion current
admits the same replacement. The resulting attached PRESTATE color term
survives; no full entropy closure is claimed.

Inputs read completely: SCB `solution_color_clock_bridge_20261026.md`
(f1644c66d1232169415e58be1322de02b0316580), SIC
`solution_color_interpolation_current_20261026.md`
(957a5aada3964f428f389fce9cee75af0ec5a645), FCE
`finite_clock_colored_entropy_balance_20261026.md`
(87305722832578d82b6424218b79195bf85bb924), TCG
`two_clock_gaussian_smoothing_20261025b.md`
(861db9db54b33cb30c83610f8904eae8525c6709), and FCR
`full_clock_color_replacement_20261026b.md`
(ee5580d7671a020f3b6d2cdf5066f05970c1f1c1).
The argument below uses FCR2's leverage calculation, not an unsupported
pointwise Hessian bound.

## HCF1. A Gaussian bilinear lemma for an arbitrary hidden prior

Let (Z,kappa,b,c) have any joint law, with Z in R^n,
|kappa|<=K and |b|,|c|<=1. Independently let G be centered Gaussian with
positive covariance Sigma. Set O=Z+G, let p>0 be its density, and put

    m_b(o)=E[b|O=o],
    R_b(o)=p(o)Cov(kappa,b|O=o),
    ell=e_v^T Sigma^(-1)e_v,
    B(a,b)=2 integral R_a partial_vv m_b.

The direction e_v is any unit coordinate vector. Both appearances of
color use the SAME hidden state/coefficient law, the SAME observation,
and the SAME external Gaussian. Then

    |B(b,b)-B(c,c)|<=C K ell ||b-c||_(L2(hidden)).              (HCF1.1)

No density, moments, derivatives, or spatial regularity of the hidden
prior are assumed. The difference b-c is an ordinary hidden random
variable; it is not evaluated at a different location.

Proof. Write S_1(G)=partial_v log G_Sigma(G) and
S_2(G)=(partial_vv G_Sigma)(G)/G_Sigma(G). Then

    E S_1^2=ell,   E S_1^4=3ell^2,   E S_2^2=2ell^2.

Let A_j(o)=E[|S_j(G)||O=o]. For |b|<=1, Gaussian differentiation gives

    |m_b'|<=2 A_1,
    |m_b''|<=2 A_2+4 A_1^2.                                  (HCF1.2)

Indeed p m_b'=q_b'-m_b p' and
p m_b''=q_b''-m_b p''-2p' m_b', with q_b=p m_b. Conditional Jensen
and the displayed Gaussian moments therefore yield

    ||m_b''||_(L2(p))<=C ell.                                (HCF1.3)

For any square-integrable a,
||Cov(kappa,a|O)||_(L2(p))<=2K||a||_2. Thus

    |B(a,b)|<=C K ell ||a||_2,    |b|<=1.                    (HCF1.4)

The reverse slot needs an adjoint estimate; it does not follow by
assuming B is symmetric. Write

    r_b=p E[kappa b|O],   r=p E[kappa|O],   q_b=p E[b|O].

Then R_b=r_b-r m_b, so

    R_b''/p=r_b''/p-(r''/p)m_b-2(r'/p)m_b'-(r/p)m_b''.

The bounded hidden variables and Gaussian scores bound its absolute
value by C K(A_2+A_1^2). Therefore

    ||R_b''/p||_(L2(p))<=C K ell.                             (HCF1.5)

Twice integrating by parts gives B(b,a)=2 integral R_b'' m_a.
Since ||m_a||_(L2(p))<=||a||_2,

    |B(b,a)|<=C K ell ||a||_2,    |b|<=1.                    (HCF1.6)

Here the applications have |a|<=2. To justify the integrations for these
bounded labels and arbitrary prior, insert smooth compact cutoffs chi_R
with directional derivatives bounded by C/R and C/R^2. The raw Gaussian
score formulas give ||R_b||_1<=C K and ||R_b'||_1<=C K sqrt(ell).
The two cutoff errors therefore vanish. Both limiting main integrals
are absolutely integrable by (HCF1.2) and (HCF1.5). The same argument
extends (HCF1.6) to square-integrable a by truncation when required.

Finally use the exact bilinear expansion

    B(b,b)-B(c,c)=B(b-c,b)+B(c,b-c).

Equations (HCF1.4) and (HCF1.6) prove (HCF1.1).

## HCF2. The favorable diffusion quadratic form is also Lipschitz

Let A be any bounded hidden variable, |A|<=K_A, and define

    D_A(b)=integral p E[A|O] |partial_v m_b|^2.

Then

    |D_A(b)-D_A(c)|<=C K_A ell ||b-c||_2,   |b|,|c|<=1.       (HCF2.1)

For proof polarize the symmetric bilinear form
C_A(a,b)=integral r_A m_a' m_b', where r_A=p E[A|O]. Transfer the
single derivative from m_a:

    C_A(a,b)=-integral m_a partial_v(r_A m_b').

The quotient partial_v(r_A m_b')/p is bounded in absolute value by
C K_A(A_2+A_1^2), using (HCF1.2) and |r_A'/p|<=K_A A_1.
Its L2(p) norm is at most C K_A ell. Conditional-expectation contraction
then proves |C_A(a,b)|<=C K_A ell||a||_2 for |b|<=1. Polarization gives
(HCF2.1). Compact cutoffs are removed by the same score integrability;
no derivative of the hidden coefficient A is taken.

## HCF3. Application inside the SAME frozen actual jump

Use the actual frozen pre-prior P, tail maps T_q, and interpolation of
SCB/SIC. At current size q and noise age s=q-rho, the hidden current
state is Z_s=(x,v+P_rho T_q(B_s)), the coefficient is

    kappa_s=(partial_b P_rho T_q(B_s))^2/2,

and the TRUE martingale color and attached pre-jump color are

    b=zeta_s=E[f(t,x,v+T_q(B_q)) | prestate,B_s],
    c=f_0=f(t,x,v).

The observation adds an independent Gaussian with covariance
Sigma=2a[C_h+rho E_v], where a lies in a fixed positive interval below
l^2/2. In scalar phase space,

    ell=1/[2a(rho+A_h)].                                      (HCF3.1)

Both colors remain attached to the SAME current state Z_s. The kernel
and current state law are unchanged. Conditional Jensen gives

    ||zeta_s-f_0||_2^2<=e_q(P)
       :=E_(prestate,B_q)|f(t,x,v+T_q(B_q))-f(t,x,v)|^2.        (HCF3.2)

Let H_s(b)=2 integral p Cov(kappa_s,b|O) partial_vv m_b and
D_s(b)=-2 integral p E[kappa_s-a|O]|partial_v m_b|^2.
Equations (HCF1--3) imply

    |H_s(zeta)-H_s(f_0)|+|D_s(zeta)-D_s(f_0)|
                   <=C sqrt(e_q(P))/(rho+A_h).                (HCF3.3)

This is an actual integrated Gaussian estimate, not a pointwise claim
that arbitrary posterior Hessians are controlled by posterior variance.
The bound remains valid for q-dependent maps with the same derivative
bounds, and for a finite current annulus as a restriction of the integral.

## HCF4. The square-integrable full-clock leverage removes both cutoffs

Define B_H(q)=E_copy integral_0^H log(1+q/A_h)dh. FCR2 proves

    B_H(q)<=C H log(1+q^alpha/H).

Its SECOND moment against the full current clock is finite, uniformly
at the exact scale

    integral_0^infinity B_H(q)^2 nu(dq)<=C H.                  (HCF4.1)

Indeed substitute z=q^alpha/H; apart from structural constants, the
right integral equals

    H integral_0^infinity log^2(1+z) z^-2 dz<infinity.

The integral is finite both at zero and infinity. Thus all current q
and all auxiliary h down to zero can be retained here. Applying (HCF3.3)
and then Cauchy--Schwarz in q gives

    E_copy integral_0^H dh integral_0^infinity nu(dq)
       integral_0^q [|H_s(zeta)-H_s(f_0)|
                          +|D_s(zeta)-D_s(f_0)|]ds
          <=C integral_0^infinity B_H(q)sqrt(e_q(P))nu(dq)
          <=C sqrt(H Gamma_P),                              (HCF4.2)

where the exact marginal representation gives

    Gamma_P:=E_P Gamma_K(f)=integral_0^infinity e_q(P)nu(dq).

No current-size cap, lower auxiliary-h cutoff, or same-clock prior
replacement appears. A fixed logarithmic amplitude average da/a only
changes the structural constant, since a is bounded above and away
from zero. The same proof also quantifies a microscopic current restriction:
for q<=epsilon, B_H(q)<=C q^alpha, hence

    integral_0^epsilon B_H(q)^2 nu(dq)<=C epsilon^alpha.

The martingale-color replacement error from only these current sizes is
therefore at most C epsilon^(alpha/2) sqrt(Gamma_P), independently of
H. On actual physical occupation it is at most
C epsilon^(alpha/2) sqrt(T E). This is a uniform small-q statement about
the COLOR REPLACEMENT ERROR, not about the retained attached-color
current or the copied-clock charge.

For the instantaneous color F_s=f(t,x,v+P_rho T_q(B_s)), the same full
bound follows by a separate estimate. The Gaussian receiving density
SCB3.1 is at most C s^alpha |w|^(-1-2alpha); hence

    E_P|F_s-f_0|^2<=C s^alpha Gamma_P.

Use this in the Gaussian bilinear lemmas and integrate as in FCR5.
The kernel J_H(s) there satisfies

    integral_0^infinity s^(alpha/2) J_H(s)ds<=C sqrt(H),

by scaling s=H^(1/alpha)t and the bounds
J_1(t)<=C/t for t<=1 and J_1(t)<=C t^(-1-alpha)log(e+t) for t>=1.
Both resulting powers are integrable. Thus (HCF4.2) holds also with
zeta replaced by the instantaneous color F, under the original stable
lower bound. FCE itself requires the martingale-color version.

## HCF5. Actual physical occupation and the surviving frozen current

Let the current pre-prior be the actual clock-conditioned prior at
physical age r; it may vary arbitrarily with r and with the revealed
clock. No future clock is included. Let the same actual solution have
original energy budget

    E=E_actual integral_0^tau Gamma_K(f)(physical age,Z_r)dr,
    tau<=T.

Conditionally apply (HCF4.2), average over actual clock histories, and
use Cauchy--Schwarz in physical time. The complete integrated replacement
error is at most

    C sqrt(H T E).                                           (HCF5.1)

This controls the absolute difference of both quadratic currents,
not merely their signed sum, with all current clock sizes retained.
For a finite-clock FCE law, restrict q to its actual annulus and use its
actual Gamma; the same bound follows because (HCF4.1) holds on the
larger full clock. This is uniform in that current annulus.

After replacement the surviving expression is exactly

    -2 integral p E[kappa_s-a|O] |partial_v E[f_0|O]|^2
       +2 integral p Cov(kappa_s,f_0|O)
                                      partial_vv E[f_0|O].    (HCF5.2)

The label f_0 is constant along the CURRENT frozen Brownian interpolation,
but depends on its hidden prestate. Its current location still depends
on q,s and the state-dependent map. Consequently neither the covariance
term nor its spatial information effect is paid by (HCF5.1).
The source/color martingale current is separately paid by SIC4.

This result does not freeze f_0 to an INITIAL population label across
physical time. Such an error does not inherit (HCF3.2)'s q-dependent
terminal increment and cannot be inserted in the full-clock estimate.
It also does not remove copied-clock omitted charge or actual exit
entropy, prove projected occupation, or close the target estimate.
The constructive gain is a rigorous all-clock passage from the true
solution color to the attached pre-jump color in the actual Hessian
and diffusion terms, at the original energy scale sqrt(H T E).
