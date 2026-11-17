# Averaging the native label before absorbing the variance source

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **ASC28**, version 1.
Status: complete proposed improvement of MSC28's fixed-regularization source
bound; independent audit requested. The endpoint and true-exit obligations
are retained.

## 1. Exact premise and improved conclusion

Use the SAME prior, original full even row, actual Gaussian observation,
normalized label moment states and live-label identity as GMC28 and MSC28.
The live label belongs to `[0,1]`, `0<p<=1/2`, and `0<epsilon<=1` is fixed.
At an observation sender state `S`, let

    u_S=E[F|Y], V_S=Var(F|Y), s=V_S+epsilon.

At the shifted receiving observation state `T`, put `t=V_T+epsilon` and
`d=u_S-u_T`. The concave moment Bregman divergence is exactly

    B_g(S,T)=B_power(s,t)+p t^(p-1)d^2,
    B_power(s,t)=t^p+p t^(p-1)(s-t)-s^p.             (ASC1)

MSC28 bounded the label-gradient difference before averaging in the
sender label. Averaging first improves its bracket error by one full
power of the variance floor. The complete all-mark source estimate is

    J_frozen+N_jump
      >=(lambda/8)int D_(Lw)nu(dw)
         -p C kappa^sigma E_epsilon
         -C_(lambda,Lambda) p epsilon^(p-1) mu Gamma_q(F,F)
         +Q_receiving,                              (ASC2)

where `Q_receiving>=0` is the EXACT GMC/MSC receiving square. There is
no Gaussian leverage factor in the new bracket error. The drift error
remains bounded by `2p epsilon^(p-1) mu|b_F|`.

## 2. A weighted power co-coercivity inequality

For every `s,t>0` and `0<p<=1/2`,

    p^2 s[t^(p-1)-s^(p-1)]^2
      <=4p min(s,t)^(p-1) B_power(s,t).             (ASC3)

In particular the right side is at most
`4p epsilon^(p-1) B_power(s,t)` if `s,t>=epsilon`.

To prove ASC3, set `r=s/t` and

    b(r)=1+p(r-1)-r^p.

After cancelling the common scale, the assertion is

    p r[1-r^(p-1)]^2<=4 min(r,1)^(p-1)b(r).        (ASC4)

For `r>=1`, concavity of `x^(2p)` at `x=1` gives
`r^p<=(1-2p)+2p sqrt(r)`. Hence

    b(r)>=p(sqrt(r)-1)^2.

Also `r^(p-1)>=1/r`, so

    p r[1-r^(p-1)]^2
       <=p(r-1)^2/r<=4p(sqrt(r)-1)^2.

This proves ASC4 on that side. For `0<r<=1`, the second derivative
of `-r^p` on `[r,1]` is at least `p(1-p)`, giving

    b(r)>=p(1-p)(1-r)^2/2>=p(1-r)^2/4.

After dividing ASC4 by `r^(p-1)`, its left side is
`p r^p[1-r^(1-p)]^2<=p(1-r)^2`, since `r^(1-p)>=r`.
This proves the other side. Equality at `s=t` follows by continuity.

The use of the SENDER variance factor `s` is essential; this is not
a better uniform pointwise Hessian bound on all labels.

## 3. The actual sender posterior supplies that variance factor

For one original mark, write `m_y` for the unnormalized sender phase/
label measure after multiplying by its Gaussian observation density.
Its mass is the actual parent density `P_y`. The actual mark coefficient
`q` remains inside each integral, with `lambda<=q<=Lambda`.
Let `D` denote the actual native label increment on that mark.

The exact difference of the two label derivatives is

    Delta ell'(f)=2p t^(p-1)d
                   +2p[t^(p-1)-s^(p-1)](f-u_S).     (ASC5)

Because S is the ordinary posterior of this SAME sender measure,

    int (f-u_S)^2 m_y(df,dz)=P_y V_S<=P_y s.

The bound on `q`, the inequality `(a+b)^2<=2a^2+2b^2`, ASC1 and ASC3
therefore give

    int q |Delta ell'(f)|^2 m_y(df,dz)
        <=40 Lambda p epsilon^(p-1) P_y B_g(S,T).  (ASC6)

Explicitly, the mean-difference part costs at most
`8 Lambda p epsilon^(p-1) P_y [p t^(p-1)d^2]`, and the centered-label
part costs at most
`32 Lambda p epsilon^(p-1) P_y B_power(s,t)`.
No independence of `q`, `D` and the sender label is assumed.

Cauchy--Schwarz under the ORIGINAL weighted sender measure gives

    int q D Delta ell'(f) dm_y
      >=-eta P_y B_g(S,T)
         -(10 Lambda p/eta)epsilon^(p-1) int q D^2 dm_y
                                                               (ASC7)

for every `eta>0`. Thus the required averaging was performed before
Young's inequality. A label-weighted source was not replaced by its
unweighted mean or by a receiving posterior.

## 4. Same reserve, all marks, actual Gaussian copy

MSC28's algebraic split `q=lambda/2+(q-lambda/2)` gives, for EVERY mark,

    J_frozen,h>=(lambda/4)D_h
                         -p C min(b_h,1)E_epsilon.

Its exact orientation identity is

    (1/2)sum_(+,-)int P_y B_g(S_y,S_(y+-h))dy=D_h/2.

Take `eta=lambda/4` in ASC7, pair both orientations, and retain the
positive receiver square from GMC21. At most `lambda D_h/8` is spent,
so integration over the original full stable measure proves ASC2.
The same finite-annulus and fixed-positive-regularization justifications
as MSC apply; no small or large physical mark is omitted.

GMC/DFG's defective Fisher bridge now absorbs the ACTUAL backward
kinetic Gaussian derivative with a smaller fixed structural covariance
amplitude. The resulting adverse exponent is still `gamma=C_* p`,
with `C_*` structural and independent of epsilon. The complete native
source measure, apart from literal killing, is bounded by

    C p epsilon^(p-1)
          [E integral Gamma_q(F,F)dt+E TV(A)].        (ASC8)

At fixed `p,epsilon`, horizon integration with `gamma<1` prices this
measure independently of the fine Gaussian floor. This is stronger
than MSC14, which had `epsilon^(p-2)` on the bracket part.

## 5. Remaining baseline and receiving limitations

ASC does not pay true killed-path entropy sinks. Their regularized
first variations still have size up to `C(1+p epsilon^(p-1))`, while
the known gray-stop mass is only `C/log L`. Taking epsilon to be a
power of alpha cannot discard that debit.

On an unchanged live field, the identity face remains
`epsilon^p mu(1)`. The unregularized variance tends to zero at identity
observation, but there is still no suitable uniform native fine rate
after the actual clock and all sources are included.

For comparison, an age-dependent floor `epsilon(r)=epsilon_0 r^beta`
would require `beta p>gamma` to make the baseline negligible after
the integrating factor. Uniform horizon payment of ASC8 would require
`gamma+beta(1-p)<1`. With `gamma=C_*p`, both can hold only if
`C_*<1`. Thus the improved source removes MSC's extra factor two in
this elementary schedule test, but does not by itself remove arbitrary
contrast from the endpoint problem. No conclusion about more general
signed or native-specific regularizations is drawn.

Sources: GMC28 v1 `84384f4090d427bf3c7e03e29db0a94ea8959f01`;
MSC28 v1 `11039302ef68962f96bc3bb8fcdb0cf55f3c1155`;
DFG28 v1 `6c45f5ef67f64b5b5614a29d4c998a536cff4dde`.
The sender-variance averaging was proposed by root; receiving_exit
independently reconstructed ASC3--7, including the constant 4 in ASC3.
An independent review of this complete written note is requested.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
