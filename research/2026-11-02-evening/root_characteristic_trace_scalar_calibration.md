# Why the paid upper bands do not alone give an absolute characteristic trace

Date: 2026-11-02. Author: `/root`.
Status: explicit scalar calibration; independent algebra audit requested.
This is NOT an actual kinetic law, a claimed stable-channel realization,
or a counterexample to the target. It tests the exact differential
identity and quantitative scalar inequalities presently used in ASR/LIW.

## CTC1. The interfaces being tested

ASR (`copy_independent_amplitude_and_true_wedge_budgets.md`,
`00fc07d6a6c2241bb925f5e116b475342fe3c754`) and LIW
(`entropy_log_inflated_characteristic_wedge.md`,
`a516bd5fb2e7b2b0502eac421e780a1872c18072`) retain

    D_A R=-T,  D_A=partial_t-partial_h-A h^sigma partial_a,
    L(h)=A h^(1+sigma)/(1+sigma).

They use a nonnegative amplitude-increasing risk R, its genuine scalar
decrement `e(a)=R(a)-R(a/2)`, the response bound

    |T(t,h,a)| <= C h^sigma a^(-1) sqrt(R(t,h,a)e(t,h,a)),

and the sharp-window risk rate `R<=C[log(1/h)]^(-beta)`.
The following family satisfies these displayed interfaces, the
constant-amplitude restart bound `a partial_a R<=C e`, and the tight
upper-band budgets. Its natural-scale absolute response nevertheless
has infinite integral at zero when `1/2<beta<1`.

This does not exclude an estimate using additional actual-row,
posterior-representation or original-profile information. It identifies
what cannot be concluded from the displayed scalar bounds alone.

## CTC2. Explicit functions and amplitude monotonicity

Fix `sigma>0`, `A>0`, `1/2<beta<1`, and write `kappa=1+sigma`.
Take `0<h<H` with H sufficiently small, and `0<a<a_*<1/4`.
Set

    S=log(1/h),  ell(a)=log(e+1/a),
    r(a)=rho ell(a)^(-beta),  c=a/L(h),
    q(c)=1/(1+c^2),  b(S)=1/2+(1/8)sin S,
    R(t,h,a)=r(a)[1-b(S)q(c)].                       (CTC2.1)

The expression is independent of t. Choose one fixed small `rho>0`,
for example rho=1/8. Then `0<R<1/4`, and R decreases to zero as a
decreases to zero for each fixed h. Since `3/8<=b<=5/8`,

    (3/8)r(a)<=R(t,h,a)<=r(a).                      (CTC2.2)

Also `r'>0` and `q'<0`, so `partial_a R>0`. The decrement is exactly

    e=[r(a)-r(a/2)] [1-bq(c)]
                   +r(a/2)b[q(c/2)-q(c)] >0.       (CTC2.3)

Uniformly for `0<a<a_*`, elementary one-variable estimates give

    r(a/2) comparable to r(a),
    r(a)-r(a/2) comparable to r(a)/ell(a),
    q(c/2)-q(c) comparable to c^2/(1+c^2)^2.

Consequently, with positive constants depending only on beta and a_*,

    e comparable to r(a)[ell(a)^(-1)+c^2/(1+c^2)^2]. (CTC2.4)

The comparability is global in `c>0`. The exact derivative

    a partial_a R
      =a r'(a)[1-bq(c)]+2b r(a)c^2/(1+c^2)^2

is therefore at most `C e`, giving the stated restart inequality.
For every fixed C0, throughout `a<=C0 h^sigma` and sufficiently small
h we have `ell(a)>=sigma S-C`; hence R obeys the HCT-type risk rate.
Integrating over any fixed physical time interval only multiplies
these bounds by its length.

## CTC3. Exact response and the square-root inequality

Define T by the exact identity `T=-D_A R`. Since `L'=A h^sigma`
and `L'/L=kappa/h`, direct differentiation gives

    T = r(a) cos(S) q(c)/(8h)
        +kappa r(a)b(S)(c-1)q'(c)/h
        +kappa L(h)r'(a)[1-b(S)q(c)]/h.             (CTC3.1)

In particular no differential residual is ignored. Using
`a r'(a)<=C r(a)/ell(a)` and the rational formula for q,

    |T| <= C r(a)/h [1/(1+c^2)+1/(c ell(a))].       (CTC3.2)

On the other hand, CTC2.2--4 imply

    c^(-1)sqrt(R e)
       >= c_1 r(a)[1/(1+c^2)+1/(c sqrt(ell(a)))],

after decreasing the fixed positive constant c_1. Since
`h^sigma/a=kappa/(A h c)` and `ell(a)>1`, this proves precisely

    |T|<=C h^sigma a^(-1)sqrt(R e).                 (CTC3.3)

The constant is finite and independent of t,h,a. Thus the entire
absolute response satisfies the same structural type of estimate used
in the paid wedge arguments.

## CTC4. Every required upper-band estimate holds

Choose the LIW upper amplitude `U(h)=L(h)S^k`, where
`0<eta<beta` and `k>1+eta-beta`. Then

    ell(U) comparable to S,   c_U=S^k,
    e(t,h,U) <= C S^(-beta)[S^(-1)+S^(-2k)].        (CTC4.1)

Both exponents in

    integral_0^H S^eta e(t,h,U) dh/h
       <= C integral_(S_H)^infinity
                   [S^(eta-beta-1)+S^(eta-beta-2k)]dS

are integrable, and this tail decreases to zero with H. The first
uses eta<beta; the second follows from the stronger LIW condition
on k. The restart inequality also pays
`integral S^eta U partial_a R(U) dh/h`.

If `1-beta<eta<beta`, the critical product is summable, either by
the LIW Cauchy--Schwarz argument or directly from

    sqrt(R(U)e(U)) <= C S^(-beta)[S^(-1/2)+S^(-k)].

Indeed beta>1/2 and beta+k>1. Equation CTC3.1 further gives

    |T(t,h,U)| <= C h^(-1)
                          [S^(-beta-2k)+S^(-beta-k-1)],

so the upper response has a finite absolute dh tail, tending to zero.
The much wider upper amplitude `B h^sigma` also has a tight budget:
there `c` is comparable to `1/h`, and the second term of CTC4.1 is
replaced by an exponentially small term in S.

All finite-rectangle identities and the actual signs of their four
scalar faces remain exact because R and T are smooth at positive
h,a. There is no missing upper-band estimate in this calibration.

## CTC5. The natural response has no absolute trace budget

At `a=L(h)`, the middle term of CTC3.1 vanishes exactly. Therefore

    T(t,h,L(h))
      =r(L(h))cos(S)/(16h)
        +kappa L(h)r'(L(h))[1-b(S)/2]/h.            (CTC5.1)

The last term is `O(h^(-1)S^(-beta-1))`, whose absolute integral
at zero is finite. The first term has infinite absolute integral:

    integral_0^H r(L(h))|cos(log(1/h))| dh/h
       comparable to integral_(S_H)^infinity S^(-beta)|cos S|dS
       =infinity.

The assertion follows by integrating on the fixed positive-length
portion of each period on which `|cos S|>=1/2`. Subtracting the
integrable second term does not remove this divergence.

In contrast the SIGNED integral converges and is just the natural
risk face: `T(t,h,L(h))=d[R(t,h,L(h))]/dh`, and that risk tends to
zero as h tends to zero. Thus a signed rectangle estimate cannot be
replaced by an absolute one. Truncating at `h0=alpha^p` gives a growing
absolute integral of order `[log(1/alpha)]^(1-beta)`, while every
upper-band tail bound above remains uniform.

The oscillation is precisely in the hidden-h dependence of the band
risk. The full actual kinetic dynamics may forbid this scalar pattern;
the current ASR/LIW inequalities do not. An eventual proof must use
that additional structure or avoid the absolute characteristic-trace
step altogether.
