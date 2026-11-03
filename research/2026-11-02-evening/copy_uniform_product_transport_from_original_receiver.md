# Uniform microscopic product transport from the original receiving profile

Date: 2026-11-03. Author: `/root/copy_current`.
Status: complete auxiliary estimate; independent audit requested.
This uses NBM's existing logarithmic-block argument for a different,
source-paid receiver color. It pays a uniform microscopic TRANSPORT
current for PVB's product observer on a fixed genuinely velocity-killed
law. It supplies no macroscopic sign or communication conclusion.

## UPT1. Keep the observed velocity and use the ORIGINAL receiver color

Use FCT's one fixed Q law and channel q_c, with the original deterministic
clipped profile F_alpha and a fixed initial binary I. Before a genuine
velocity exit at R, use the unnormalized alive hidden law. Independently
sample N_c, and retain

    Z=V+N_c,       J=F_alpha(t,X,Z).

J is a bounded, generally nonbinary frozen mark. It is NOT asserted to
be a martingale under actual evolution or a replacement profile. FCT's
same original receiver estimate, restricted to the alive population,
gives

    integral_0^T E_alive |J-I|dt<=C alpha.            (UPT1)

All receiving velocities Z, including those outside the alive ball,
remain in this estimate. The original spatial sharp modulus is

    |F_alpha(t,x,z)-F_alpha(t,x',z)|
       <=exp(C0 alpha)|x-x'|^(alpha/(1+sigma)).        (UPT2)

For the product observation O_h=(X+N_(B h^sigma),Z), write m_h=E[J|O_h],
b_h=E[I|O_h], and define

    r_J(t,h)=E_alive|J-m_h|^2,
    e_J(t,h)=r_J(t,h)-r_J(t,2^(-1/sigma)h)>=0.

The only varied channel is independent additive spatial stable noise;
Z is observed exactly and is unchanged throughout. Thus this is one
genuine monotone channel for every fixed t, with no changing latent shear.

## UPT2. Integrated NBM bounds hold with only a time-integrated deficit

Put s=log(1/h), and let bar r(s)=integral_0^T r_J(t,exp(-s))dt.
It is nonincreasing. At each fixed (t,Z), use the spatial level sets of
the original field F_alpha(t,.,Z). The same near-binary classification
as FCT/NBM, with epsilon=kappa alpha s, gives

    bar r(s)<=C/s,              S_0<=s<=s_alpha=C_*/alpha,
    bar r(s_alpha)<=C alpha.                         (UPT3)

The additional E|J-I|^2 term is bounded by E|J-I| and is paid by UPT1.
Constants in C_* are fixed small structural choices. A uniform-in-time
receiver estimate is unnecessary: integrate its deficit before using
Markov's bound. The spatial noise tail is uniform in the retained Z.

Independently, the estimator F_alpha(t,X+N_(B h^sigma),Z), UPT2 and a
fixed subcritical stable moment imply

    bar r(s)<=C exp[-2 alpha s/(1+sigma)].            (UPT4)

The constants remain bounded for alpha in a fixed sufficiently small
range. Consequently

    integral_(s_alpha)^infinity bar r(s)ds
                                             <=C log(e/alpha). (UPT5)

Indeed use the minimum of C alpha and the exponential UPT4. If
ell=(log 2)/sigma, the genuine band debit is

    bar e(s)=bar r(s)-bar r(s+ell),
    integral_a^b bar e(s)ds<=ell bar r(a).           (UPT6)

These are precisely NBM's quantitative ingredients, now on the
conditional product channel with the original receiver as its color.

## UPT3. A bounded hidden velocity gives an absolute square-root debit

Freeze the actual hidden law at (t,h). Its physical transport moves X
with velocity V, |V|<=R, and leaves the retained Z coordinate fixed.
Let T_tr^J be the PASSIVE information response with J held as a frozen
mark. Split the spatial stable noise into two independent half-amplitude
parts. Let A be the posterior of J under the first half observation
(X+N_(B h^sigma/2),Z), and let O be the coarse full observation.

Moving the transport derivative onto the second independent noise gives
a mean-zero score bounded by C_B R/h. The term 2J A-A^2 is independent
of that second noise. Subtracting it from the coarse perspective gives
the exact factor

                   (m_h-A)(2J-m_h-A).

Conditional orthogonality gives, also for this nonbinary J,

    E|m_h-A|^2=e_J,
    E|2J-m_h-A|^2=4r_J-3e_J.

It follows that

    |T_tr^J(t,h)|<=C_B R h^(-1)sqrt(r_J(t,h)e_J(t,h)). (UPT7)

After Cauchy--Schwarz in physical time, apply UPT3--6 on logarithmic
blocks [a,2a]. Each block below s_alpha costs C_R a^(-1/2); their
sum costs C_R S^(-1/2). The remaining interval uses UPT5 and total
band debit O(alpha). Thus

    integral_0^T integral_0^(exp(-S)) |T_tr^J|dh dt
       <=C_R[S^(-1/2)+sqrt(alpha log(e/alpha))].      (UPT8)

This is NBM's dyadic argument with its square-root response exponent.
The mean-zero transport score is what makes the bound ABSOLUTE here.
No actual time-evolution identity for the receiving mark J is used.

## UPT4. Return to the immutable label on the polynomial window

The ACTUAL immutable-label transport response T_tr^I and the passive
response T_tr^J both have the same bounded full spatial-noise score
s_tr=-V dot grad p_(B h^sigma)/p_(B h^sigma). Its size is C_R/h.
For their two posterior perspectives, boundedness of I,J,b_h,m_h gives

    E|[2I b_h-b_h^2]-[2J m_h-m_h^2]|
        <=2E|I-J|+2E|b_h-m_h|<=4E|I-J|.

Therefore UPT1 pays

    integral_0^T |T_tr^I(t,h)-T_tr^J(t,h)|dt
                                                 <=C_R alpha/h. (UPT9)

Fix p>0 and h_alpha=alpha^p. Integrating UPT9 only over
h_alpha<=h<=exp(-S), and combining it with UPT8, proves

    integral_0^T integral_(alpha^p)^(exp(-S)) |T_tr^I|dh dt
       <=C_(R,p)[S^(-1/2)+sqrt(alpha log(e/alpha))
                                      +alpha log(e/alpha)].    (UPT10)

The integral is zero if its interval is empty. In particular its
limsup as alpha decreases to zero tends to zero as S tends to infinity.
This is uniform PRELIMIT microscopic control on the polynomial window,
not just tail integrability for one compact limit.

Below alpha^p, UPT9 alone cannot be integrated to zero horizon; it would
have an infinite logarithmic length. No absolute immutable-label
transport bound is claimed there from this comparison. Likewise R is
a fixed genuine velocity cutoff in UPT10. Removing that localization,
or letting it grow, needs the actual remaining moment/exit analysis.

PVB's true time and h faces, the signed information exit perspective,
and its positive spatial-noise-removal production are unchanged. UPT10
does not make the macroscopic mixed transport current vanish or acquire
a sign. It is a source-sensitive uniform microscopic interface for the
explicit product observer.

Sources: NBM sections 2--4 at
`../../near_binary_uniform_microscopic_copy_budget_20261027a.md`,
`fb6d9edbeccc4dc30efbe578a274903e74ef5add`; FCT1--6 at
`5fc889c0851bc750b17e172711875405fe6205e5`; PVB1--4 at
`23f1616fb777c1e6510421902b8d893ef287aad8`.
