# A linear-risk logarithmic sharpening of the centered Shannon budget

Date: 2026-10-28. Author: `/root/mixed_current`.
The logarithmic cutoff and optimization were suggested by `/root`; the
shifted-score covariance proof below supplies the cancellation needed to
avoid an additional logarithm. Status: new auxiliary estimate, audit pending.

This note uses exactly the actual law, Gaussian observations, densities,
rates and entropy in `full_posterior_shannon_centered_budget.md` (FPS).
In particular neither the original coefficient nor its tagged posterior
is frozen. Set L=log(e/R), where 0<R<=1/4 is the phase observation risk.

## FPL1. A binary conditional-covariance estimate

Let O denote the observation, h=P(I=1|O), and let U,W be arbitrary random
vectors on the actual joint space, with finite q moments for q>2. Put
u_i=E[U|O,I=i] and w_i=E[W|O,I=i]. Then

    int p h(1-h) |u_1-u_0| |w_1-w_0|
       <=C R^(1-2/q) ||U||_q ||W||_q.                (FPL1.1)

The constant C can be taken independent of q>=4. To prove this, set
B_U=E[|U|^q|O]. Conditional Jensen gives

    h(1-h)|u_1-u_0|^2
       <=C [h(1-h)]^(1-2/q) B_U^(2/q).

Use the same estimate for W, multiply their square roots and apply Holder
with exponents q/(q-2),q,q. This proves (FPL1.1).

Taking U=W to be one Gaussian observation noise and using
`||G||_q<=C_d sqrt(q)` gives, by choosing q=max(4,2L),

    F_y<=C r^(-2) R L,
    F_z<=C eta^(-2) R L,
    eta^2 |F_yz|<=C (eta/r) R L.                      (FPL1.2)

Here R^(-2/q)<=e, and the last bound is Cauchy. This improves FPS3.1 from
arbitrary powers R^beta to R times one logarithm.

## FPL2. Shifted source derivatives retain the binary covariance

Fix a mark w and a shift b=s w/eta, |s|<=1. For notational clarity use
the full velocity gradient; directional components along w satisfy the
same bounds. At the ORIGINAL observation O=(Y,Z), let

    g_i=E[G_v|O,I=i],
    e_i^b=E[k_t(w) (G_v+b)
               exp(-b dot G_v-|b|^2/2)|O,I=i].

Direct Gaussian differentiation gives exactly

    grad_z log m_i=-(g_i-g)/eta,
    grad_z A_i(y,z+s w,w)=-p_i(y,z) e_i^b/eta,
    g=sum_i m_i g_i.

Consequently

    sum_i int grad_z log m_i dot grad_z A_i(y,z+s w,w)
      =eta^(-2) int p h(1-h)
                         (g_1-g_0) dot (e_1^b-e_0^b). (FPL2.1)

The common conditional component cancels exactly. This step is why a
direct absolute Hermite-times-log bound, with its avoidable extra
logarithm, is not used in the sharpening.

Apply (FPL1.1) with

    U=G_v,
    W=k_t(w)(G_v+b) exp(-b dot G_v-|b|^2/2).

Although k_t(w) may depend on the complete actual past and the initial
label, it is bounded by Lambda and independent of the newly adjoined
Gaussian noise conditionally on that past. Gaussian completion of the
square gives

    ||W||_q<=C Lambda [sqrt(q)+q|b|] exp(C q |b|^2)
            <=C Lambda sqrt(q) exp(C' q |b|^2).

Thus the absolute value of (FPL2.1) is at most

    C eta^(-2) q exp(C q |b|^2) R^(1-2/q).           (FPL2.2)

The same calculation applies to directional derivatives and gives the
bound needed in the Taylor integral of a paired jump. Integrating one
derivative by parts converts
`-int log m_i D_z^2 A_i(shift)` to the product in (FPL2.1).
All terms are integrable by (FPL1.1); phase cutoffs and then their removal
justify that integration by parts. No derivative of k_t(w) is taken.

## FPL3. The adaptive mark cutoff and the full entropy inequality

Choose q=max(4,2L) and

    epsilon=eta/sqrt(L).

For |w|<=epsilon, q|b|^2 is bounded uniformly. Therefore the paired
small-mark Taylor integral, using (FPL2.2), satisfies

    |J_(<=epsilon)|
       <=C eta^(-2) epsilon^(2-sigma) R L
       =C eta^(-sigma) R L^(sigma/2).                (FPL3.1)

The true finite-annulus reveal term for |w|>epsilon is bounded by FPS2.2:

    int_(epsilon<|w|<=R_0) p a D(tilde m||m)
       <=C epsilon^(-sigma) R
       =C eta^(-sigma) R L^(sigma/2).                (FPL3.2)

Keep the nonnegative receiving mismatch

    P_epsilon=int_phase int_(epsilon<|w|<=R_0)
                         p a D(tilde m||m') nu(dw).

For each FIXED pair of observation widths r,eta, the exact entropy obeys

    S' >= P_epsilon
       -C R [eta^(-sigma) L^(sigma/2)+(eta/r)L].      (FPL3.3)

The mark cutoff epsilon may depend measurably on the instantaneous R(t):
it only divides an already defined jump integral. By contrast eta is an
observation parameter held fixed in the time derivative. Choosing eta(t)
without its additional observation-derivative term would be incorrect.

## FPL4. A legitimate integrated optimization

Let J=[t_0,t_1] have length T_J>0 and put

    Rbar=T_J^(-1) int_J R(t)dt,
    Lbar=log(e/Rbar).

For a in (0,1], the function x[log(e/x)]^a is increasing and concave on
0<x<=1/4. Since sigma/2<1, Jensen bounds the integrated negative terms
in (FPL3.3) by

    C T_J Rbar [eta^(-sigma) Lbar^(sigma/2)
                                  +(eta/r)Lbar].     (FPL4.1)

Take the one FIXED observation width

    eta=r^[1/(1+sigma)]
                   Lbar^[(sigma-2)/(2(1+sigma))].

For sufficiently small r this lies below min(1,R_0). The result is

    int_J P_(epsilon(t)) dt
       <=S(t_1)-S(t_0)
         +C T_J r^[-sigma/(1+sigma)] Rbar
                           Lbar^[3sigma/(2(1+sigma))]. (FPL4.2)

There is no circular optimization problem if Rbar itself depends on eta:
one may instead use the spatial-only average risk Rbar_x, which bounds
Rbar for every eta. Monotonicity of x log^a(e/x) then gives (FPL4.1) with
Rbar_x,Lbar_x, and the displayed eta is chosen using those spatial-only
quantities. Formula (FPL4.2) holds with the same replacement.

This is a degree-independent, actual-coefficient Shannon budget with
linear risk up to logarithms. It still contains the negative power
r^[-sigma/(1+sigma)]. The saved LSP estimate gives only logarithmic decay
of the spatial risk, so this improvement does not make its right side
vanish. Nor does velocity-only receiving mismatch alone supply a positive
spatial-overlap lower bound. Those are the exact remaining obligations.
