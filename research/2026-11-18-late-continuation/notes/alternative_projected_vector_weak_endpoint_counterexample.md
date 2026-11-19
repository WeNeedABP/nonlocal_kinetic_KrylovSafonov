# The exact projected shell operator has no count-independent vector weak-(1,1) bound

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **KWC31**, version 1.
Status: explicit operator counterexample; independent audit requested.
This is not an actual-law counterexample and does not refute the
classical Hölder target.

AVM31 proves a count-independent `L^2` gain for an entire inner tail:
its shell gains are geometrically summable. A proposed extension would
also give the projected causal operator a count-independent weak-(1,1)
bound on vector sources `F_w`, with norm `integral sup_w |F_w|`.
Such a bound would pay a high-density source once, instead of the
entropy-tail counting function in BTR31. The exact free kinetic kernel
already rules out that proposed endpoint. No coefficient derivative or
generic singular-beam calibration is used in this countertest.

The direct input is the complete operator formula in AVM31 v1,
`alternative_all_dimensional_velocity_moment_response.md`,
blob `72a6b97900fd1a065977e2107f039cd38cc7e7b6`.
All calculations below are in scalar real phase space.

## 1. Statement with a fixed compact target and a common positive source

Fix `0<sigma<2`, a positive additive velocity symbol `a_0|eta|^sigma`,
and a nonnegative `psi in C_c^infinity(R)` equal to one near zero.
Fix `H=3`, the target

\[
K=[1,2]\times[0,2\pi],
\]

and a nonnegative smooth compact spatial cutoff `chi`, equal to one
on `[0,2pi]`. Let `g` be a nonnegative even smooth probability density
supported in `[-1,1]`, and put `g_delta(v)=delta^(-1)g(v/delta)`.

For every large integer `m` there are `m` pairwise disjoint increment
annuli `E_j`, all inside an arbitrarily prescribed inner mark region,
and multipliers `|B_w(t,x,v)|<=1`, such that for the one common source

\[
f_\delta(t,x,v)=1_{[0,H]}(t)\chi(x)g_\delta(v)
\tag{KWC1}
\]

the exact projected response satisfies

\[
\left\|\int \mathcal R_{w,\psi}^H(B_w f_\delta)\nu(dw)
                 \right\|_{L^{1,\infty}(K)}\ge c\sqrt m,
\tag{KWC2}
\]

whereas

\[
\int\sup_w|B_w f_\delta|\le\|f_\delta\|_1
                         =H\|\chi\|_1.
\tag{KWC3}
\]

The constant `c>0` is independent of `m` and `delta`. Only the common
velocity source becomes narrow as the number of channels grows.
The response is to the literal centered physical-mark sources, with
the exact additive kinetic evolution and the compact velocity test.

Consequently neither a global weak-(1,1) estimate nor such a local
estimate on this fixed `K` can have a constant independent of shell
count on the stated vector input class.

## 2. Lacunary physical channels

Choose an integer `L>=3` so large that
`2^(L/(1+sigma))>=4`. For integers `j` set

\[
n_j=2^{Lj},\qquad M_j=n_j^{1/(1+\sigma)},\qquad
E_j=\{M_j^{-1}<|w|<2M_j^{-1}\}.
\tag{KWC4}
\]

These annuli are disjoint. On `E_j` take the actual source multiplier

\[
B_w(t,x,v)=\cos(n_jx),
\tag{KWC5}
\]

and take zero elsewhere. It is even in the physical increment and
bounded by one. If desired these are deviations of permitted rows
`q=a_*+epsilon B_w` for any fixed sufficiently small positive epsilon;
no process having the artificial source KWC1 is thereby asserted.

We use a finite block `j=J,...,J+m-1`. Its starting index will be
large, and its common `delta` will satisfy
`delta M_(J+m-1)` sufficiently small. In particular all marks can lie
below any fixed positive cutoff, uniformly within this construction.

## 3. The exact scalar multiplier of each channel

At `1<=t<=2`, the Fourier transform in `x` of shell `j` is

\[
\widehat{T_jf_\delta}(t,\xi)
 =A_{M_j,\delta,t}(\xi)\,
                     \widehat{\chi\cos(n_j\cdot)}(\xi),
\tag{KWC6}
\]

where, up to the fixed Fourier normalization,

\[
\begin{aligned}
A_{M,\delta,t}(\xi)
=\int\widehat\psi(-\eta)\int_0^t\int_{1<|b|<2}
 &M^\sigma[\cos(b(\eta+s\xi)/M)-1]\\
 &\times e^{-a_0\int_0^s|\eta+u\xi|^\sigma du}
 \widehat g(\delta(\eta+s\xi))
                 |b|^{-1-\sigma}\,db\,ds\,d\eta.
\end{aligned}
\tag{KWC7}
\]

The actual source is constant in physical time during the displayed
lag range, so no frozen-time proxy has been introduced. This is AVM5
with its source Fourier factor inserted exactly.

There is a uniform bound

\[
\sup_{M\ge2,\,\delta>0,\,0\le t\le H,\,\xi\in\mathbb R}
                    |A_{M,\delta,t}(\xi)|\le C_{H,\psi}.
\tag{KWC8}
\]

To prove it, use `|ghat|<=1`. For `N=|xi|>=1`, the lower bound for
the integrated symbol in AVM6 is independent of the starting `eta`.
Writing `h=N^(1/(1+sigma))`, the absolute lag integral after the shell
rate is bounded by

\[
C M^\sigma h^{-\sigma}
        [\min((h/M)^2,1)+\eta^2 M^{-2}].
\tag{KWC9}
\]

The first term is at most `C`: below `h=M` it is `(h/M)^(2-sigma)`
and above it is `(M/h)^sigma`. The second is at most `C eta^2`
because `M^(sigma-2)<=1` and `h>=1`. Integrate against the Schwartz
function `|psihat|`. When `|xi|<=1`, the finite lag bound
`|1-cos(b(eta+s xi)/M)|<=C M^(-2)(|eta|+H)^2`
gives the same conclusion. This proves KWC8 without using the
diverging `L^2` norm of `g_delta`.

Now write `xi=M^(1+sigma) z` and `s=M^(-sigma) tau` in KWC7.
Its phase and damping become

\[
\cos(b(\eta/M+\tau z))-1,
\qquad
\exp\left[-a_0\int_0^\tau|\eta/M+u z|^\sigma du\right],
\tag{KWC10}
\]

and its source factor is `ghat(delta eta+delta M tau z)`.
The factor `M^sigma` from the shell cancels `ds` exactly.
As `M->infinity`, `delta M->0`, uniformly for `t in [1,2]` and
`z` in a fixed neighborhood of either `1` or `-1`, this converges to

\[
A_\infty(z)=\psi(0)
\int_0^\infty\int_{1<|b|<2}
[\cos(b\tau z)-1]
 e^{-a_0|z|^\sigma\tau^{1+\sigma}/(1+\sigma)}
                 |b|^{-1-\sigma}\,db\,d\tau.
\tag{KWC11}
\]

For bounded `eta` this is dominated convergence with the uniform
integrable damping in `tau`; the tail of `eta` is bounded uniformly
by the weighted Schwartz integral from KWC9. The omitted upper lag
tail tends to zero uniformly because `t M^sigma>=M^sigma`.
This proves the claimed uniform convergence. The limit is continuous
near `z=+/-1` and is even. In particular

\[
A_\infty(1)=A_\infty(-1)=-c_0<0.
\tag{KWC12}
\]

Strict negativity follows because `cos(b tau)-1` is nonpositive and
strictly negative on a positive-measure set. The integral is finite
by its quadratic behavior at zero and its damping at infinity.

## 4. Real-space localization and a fixed positive level set

The spatial cutoff is handled by the multiplier itself, not discarded.
For any fixed frequency offset `R`, KWC11--12 imply

\[
\sup_{1\le t\le2}\sup_{|\xi\mp n_j|\le R}
                 |A_{M_j,\delta,t}(\xi)+c_0|\longrightarrow0
\tag{KWC13}
\]

as `M_j` grows and `delta M_j` tends to zero. The uniform global bound
KWC8 and the `L^2` tail of `chihat` then give

\[
\sup_{1\le t\le2}
\|T_jf_\delta(t,\cdot)+c_0\chi\cos(n_j\cdot)\|_{L^2_x}
\longrightarrow0.
\tag{KWC14}
\]

This is just Plancherel applied separately to the two translates of
`chihat`. For each finite `m`, first choose a Fourier-tail cutoff `R`,
then a sufficiently large common starting index `J`, and finally a
sufficiently small common `delta M_(J+m-1)`. This makes each error in
KWC14 at most `m^(-2)`. Consequently on the fixed target `K`,

\[
\sum_{j=J}^{J+m-1}T_jf_\delta(t,x)
 =-c_0\sum_{j=J}^{J+m-1}\cos(n_jx)+\mathcal E_m(t,x),
\qquad \|\mathcal E_m\|_{L^2(K)}\le m^{-1}.
\tag{KWC15}
\]

The integer lacunary sum `S_m(x)=sum_j cos(n_jx)` has

\[
\int_0^{2\pi}S_m^2=\pi m,\qquad
\int_0^{2\pi}S_m^4\le C m^2.
\tag{KWC16}
\]

For the second inequality expand into exponentials. Because the ratio
of successive frequencies is at least eight, a signed relation among
four frequencies can only cancel through equal-size pairs. There are
`O(m^2)` such terms. The elementary Paley--Zygmund inequality applied
to `S_m^2` shows that `|S_m|>=c sqrt(m)` on a set of fixed positive
length, uniformly in `m` and `J`. Alternatively the same assertion
follows directly by splitting its second moment and using its fourth.

Chebyshev applied to the error in KWC15 removes only `O(m^(-3))`
spacetime measure at a threshold proportional to `sqrt(m)`. Hence the
full response has magnitude at least `c sqrt(m)` on a fixed positive
measure subset of `K`. This proves KWC2 and completes the counterexample.

## 5. Exact limitation and remaining full-tail question

The input is a common positive density with bounded total mass, with
the increment channels given by bounded multipliers. Thus the example
tests the very vector source norm required for arbitrary `B_w f`;
it does not rely on assigning a separate unrelated source to each shell.
Its entropy is large: `E(f_delta)` grows like `log(1/delta)`. The
failure therefore does not contradict AVM's `L^2` gain or BTR's paid
entropy-tail bound.

Most importantly, KWC1 is held artificially narrow in velocity for
an entire fixed physical interval. It is **not** asserted to be the
actual occupation density of an admissible full-row kinetic process.
A source-sensitive estimate exploiting the real forward equation or
its velocity dispersion is still possible. The counterexample blocks
only a count-independent weak-(1,1) step for the free projected causal
operator on the larger vector-input class.

The full-inner-tail question remains: for actual rows
`q=a_0+B 1_(|w|<epsilon)` with fixed bounds, does the physical
spatial-occupation response tend strongly to the additive reference
as `epsilon->0`, despite arbitrary dependence inside all smaller
shells? KWC supplies no negative answer to that question. It specifies
why a generic vector Calderon--Zygmund endpoint alone cannot answer it.
