# Exact receipt-time intervals sharpen the full-tail lag gain

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **RTI31**, version 1.
Status: written auxiliary refinement; independent audit requested.

Use the actual scalar full-tail first-record construction FTL31 v1,
blob `cdfb1cfe575b51a297e2842734fbb6f6020c8980`, independently audited
in `../audits/alternative_audit_full_tail_lag_minorant.md`, blob
`6ba91a32f3f5abf1a82f31e18aa2a5441f043086`. Keep its original laws,
full receiving marks, own-record retention and common label measure.

The improvement below uses the position of the common intercept inside
its full interval. It gives a sharper actual lag envelope without any
temporal density assumption or additional conditioning of an original
law. It does not pay the waiting cost of later retries.

## 1. Every common label confines both actual receipt times

Use FTL's notation

\[
|X_s|\le R,\quad |V_t|\le M\text{ before the retained tag},
\quad C_0=M+2R/h,\quad D=C_0+M=2M+2R/h,
\]

and its common labels

\[
c>C_0,\qquad -R-h(c-C_0)\le b\le-R.
\tag{RTI1}
\]

For a genuine retained receipt at `T=s+theta`,
`b=X_T-theta c`. Before that receipt, the original intercept
`F_c(t)=X_t-(t-s)c` has speed between `-(c+M)` and `-(c-M)`.
Its actual initial value belongs to `[-R,R]`. Consequently

\[
\frac{-R-b}{c+M}\le\theta\le\frac{R-b}{c-M}.
\tag{RTI2}
\]

The interval may be intersected with `[0,h]`; omitting that extra
restriction only enlarges it. Both accepted margins have the same
`(b,c)`, so every joining over their common labels satisfies

\[
\Delta\le
\frac{R-b}{c-M}-\frac{-R-b}{c+M}
=\frac{2Rc-2bM}{c^2-M^2}.
\tag{RTI3}
\]

This argument applies to the actual pre-tag histories. A receiving
velocity jump does not alter the receiving position.

## 2. The exact normalized envelope and its independent label variables

Set

\[
U=\frac{c+M}{D},\qquad z=\frac MD\in(0,1/2],\qquad
S=\frac{-R-b}{h(c-C_0)}\in[0,1].
\tag{RTI4}
\]

Under the normalized FTL common label measure, `U` has density

\[
\sigma(\sigma+1)(u-1)u^{-2-\sigma}1_{\{u>1\}}\,du,
\tag{RTI5}
\]

and `S` is independent uniform on `[0,1]`. Indeed the change from
`b` to `S` has Jacobian `h(c-C_0)`, which is exactly the width
already used to obtain the marginal (RTI5).

Equation (RTI3) becomes

\[
\frac\Delta h\le W_z(U,S):=
\frac{U(1-2z)+2Sz(U-1)}{U(U-2z)}.
\tag{RTI6}
\]

For fixed `U>1`, the right side is increasing in `S` and equals
`1/U` at `S=1`. More precisely,

\[
\frac S U\le W_z(U,S)\le\frac1U<1.
\tag{RTI7}
\]

The lower inequality follows by subtracting `S/U`: its numerator
is `U(1-2z)(1-S)>=0`. The lower bound is a statement about this
explicit envelope, not about the actual lag.

In particular every accepted output pair obeys the sharper bound

\[
\boxed{\quad \Delta\le h/U.\quad}
\tag{RTI8}
\]

It improves FTL's convenient estimate `Delta<=2h/U` using only
information already contained in the retained label.

## 3. All positive moments and the exact logarithmic improvement

Let `m` be the original common mass. For every `q>0`,

\[
\boxed{\quad
\frac1m\int\Delta^q\,d\pi
\le h^q\frac{\sigma(\sigma+1)}{(\sigma+q)(\sigma+q+1)}<h^q.
\quad}
\tag{RTI9}
\]

No restriction `q<=1` is needed. The moment is simply the negative
`q` moment of (RTI5).

The full common intercept provides an additional gain. Put

\[
A_z(u)=\frac{u(1-2z)}{u-2z}\in[0,1],
\qquad W_z(u,S)=u^{-1}[A_z(u)+(1-A_z(u))S].
\tag{RTI10}
\]

Conditional integration in `S` gives

\[
E_S W_z(u,S)^q
=u^{-q}\frac{1-A_z(u)^{q+1}}{(q+1)(1-A_z(u))},
\tag{RTI11}
\]

with its continuous value at `A=1`. Thus its exact moment factor lies
between `1/(q+1)` times the factor in (RTI9) and that factor itself.

For logarithms define the continuous endpoint values of

\[
\kappa(A)=1+\frac{A\log A}{1-A},\quad
\kappa(0)=1,\quad\kappa(1)=0.
\tag{RTI12}
\]

Then

\[
E[-\log W_z(U,S)]
=g_{\rm int}(\sigma,z)
:=\frac1\sigma+\frac1{\sigma+1}+E\kappa(A_z(U)).
\tag{RTI13}
\]

In particular

\[
g_{\max}:=\frac1\sigma+\frac1{\sigma+1}
\le g_{\rm int}(\sigma,z)\le g_{\max}+1,
\tag{RTI14}
\]

and

\[
\frac1m\int\log(\Delta/h)\,d\pi
\le-g_{\rm int}(\sigma,z).
\tag{RTI15}
\]

The actual logarithmic lag may equal minus infinity. The explicit
envelope has finite logarithmic moments. At `z=1/2` (zero initial
position radius), `W=S/U` and the upper gain in (RTI14) is attained.
As `z` tends to zero, the gain tends to `g_max`.

Constant thinning preserves the entire `(U,S)` distribution. The
reflected negative receiving channel gives the same formulas, and both
tails may be combined as in FTL.

## 4. Receiving-time moments also control deterministic stage endpoints

One useful bookkeeping consequence is independent of the lag bound.
On `U>=4` and `S>=1/2`, (RTI2) gives

\[
T-s\ge\frac{h(c-C_0)S}{c+M}
 =hS\frac{U-1}{U}\ge3h/8.
\tag{RTI16}
\]

This label event has a structural positive fraction of every full-tail
common measure. It retains a structural positive fraction if the
receiver is restricted to `U>=L>=1` and then thinned constantly:
the fraction is at least one half of the original probability `P(U>=4)`.
Consequently, in such a complete multistage protocol, a positive moment
of either actual receipt time controls the same positive moment of
the deterministic right endpoint of its acceptance stage. This follows
by summing (RTI16) over the disjoint accepted stages, and using `T>=s`
on every receipt. It justifies the positive logarithmic endpoint terms
when stage ratios are not uniformly bounded.

## 5. Scope for the logarithmic retry ledger

For the geometric protocol of CLR31, the corrected exact **envelope**
logarithm is

\[
\log t_0-g_{\rm int}(\sigma,z)
 + (\log2)\sum_{j\ge1}\delta_j.
\tag{RTI17}
\]

The actual accepted lag can be smaller still. The new gain improves
the former local envelope by a finite structural amount; it does not
remove the positive waiting term.

For a receiving cutoff `U>=L`, (RTI7) and independence of `S` show
that this interval envelope's conditional gain is at most

\[
\log L+g_{\max}+1.
\tag{RTI18}
\]

Thus the high-contrast waiting obstruction proved for the old envelope
must be recomputed with this possible extra unit of gain; its
`lambda^(-1)` waiting growth is not canceled by the refinement.
These are scoped certificate statements, not lower bounds on the
optimal actual common-label lag or a resolution of the target.
