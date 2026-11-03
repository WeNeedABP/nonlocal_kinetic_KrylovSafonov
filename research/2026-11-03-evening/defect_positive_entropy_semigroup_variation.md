# Positive terminal mass and a sharp modulus pay the periodic absolute-work calibration

Date: 2026-11-03. Author: `/root/defect`.
Status: complete auxiliary estimate; independent reconstruction requested.
Abbreviation: PEV. This is a positive result in the uniform-periodic
observation class used by AWO. It does not supply the missing occupation
comparison for the normalized original two-anchor law.

The AWO construction has small bracket and one-color fidelity, but it does
not have the complete sharp-alpha modulus together with `L1` fidelity
`O(alpha)`. This note proves that those additional conditions really do
exclude an absolute-work obstruction in AWO's uniform spatial setting.
Positivity improves the usual square-function estimate from an `L2`
quantity to a quantity proportional to the terminal `L1` mass.

## PEV1. An abstract invariant-semigroup estimate

Let `(E,mu)` be a probability space, and let `P_r` be a Markov semigroup
preserving `mu`. Suppose it has positive kernels `p_r(x,y)` relative to
`mu`, is differentiable for `r>0`, and satisfies

\[
 \left|r\,\partial_r p_r(x,y)\right|\le A p_r(x,y).
                                                               \tag{PEV1}
\]

The bound is on the derivative of the kernel itself. It is not inferred
from an operator norm or asserted for a general state-dependent row.
Write `L` for the semigroup generator. Let `0<=F<=1`,

\[
 g_r=P_rF,\qquad m=\int F\,d\mu,\qquad
 H(r)=\int g_r\log g_r\,d\mu,
\]

with `0 log 0=0`. Assume `0<m<1`; the two extreme cases are constant
almost everywhere and have zero derivative. Jensen and invariance give

\[
 m\log m\le H(r)\le H(0)\le0,
 \qquad D:=H(0)-m\log m\le m\log(1/m).                \tag{PEV2}
\]

For every `r>0`, the following weighted derivative estimate holds:

\[
 r^2\int{(Lg_r)^2\over g_r}\,d\mu
       \le8A^2[H(r/2)-H(r)].                            \tag{PEV3}
\]

Here and below the integrand is zero on a zero component of `g_r`.
For a strictly positive kernel and `m>0`, no such component occurs.

### Proof of PEV3

Put `s=r/2` and `h=P_sF`. Fix `x`, and use the probability measure
`nu_x(dy)=p_s(x,y)mu(dy)`. Its score

\[
 b_x(y)=s\,\partial_s p_s(x,y)/p_s(x,y)
\]

has `nu_x` mean zero and absolute value at most `A`. Also
`q_x(y)=h(y)/g_r(x)` is a probability density relative to `nu_x`.
The semigroup identity gives `L g_r=(\partial_sP_s)h`, with `h`
held fixed in this last differentiation. Thus

\[
 s Lg_r(x)=g_r(x)\int b_x(q_x-1)\,d\nu_x.
\]

The elementary probability-density inequality
`(integral |q-1| dnu)^2<=2 integral q log q dnu` yields

\[
 {s^2(Lg_r(x))^2\over g_r(x)}
 \le2A^2\{P_s(h\log h)(x)-g_r(x)\log g_r(x)\}.
\]

Integrating and using invariance proves PEV3. The probability-density
inequality can, for example, be verified by projecting onto `{q>=1}`,
using convexity on that set and its complement, and applying
`D_Ber(p||q)>=2(p-q)^2` to the resulting two-point distributions.
That final scalar inequality follows by differentiating twice in `p`:
`partial_p^2 D_Ber=1/[p(1-p)]>=4`, with zero value and slope at `p=q`.
There is no assumed logarithmic Sobolev inequality in this argument.
For non-strictly positive `F`, apply the argument to
`(F+eta)/(1+eta)` and let `eta` decrease to zero.

## PEV2. Entropy pays the complete logarithmic derivative square function

For `0<tau<R`, integrate PEV3 against `dr/r`. The entropy difference
telescopes exactly:

\[
\begin{split}
 \int_\tau^R[H(r/2)-H(r)]{dr\over r}
 &=\int_{\tau/2}^{\tau}H(s){ds\over s}
       -\int_{R/2}^{R}H(s){ds\over s}\\
 &\le(\log2)D.
\end{split}
\]

Consequently

\[
 \int_\tau^R r\int{(L P_rF)^2\over P_rF}\,d\mu dr
          \le8A^2(\log2)D.                            \tag{PEV4}
\]

The equality above remains valid if the two endpoint intervals overlap;
it is an identity of signed integrals. No monotone convergence of a
signed integrand is being used. Each entropy difference in the original
integral is nonnegative by Jensen.

Applying Cauchy--Schwarz on `(r,x)` with weights `g_r/r` and `r/g_r`
now gives

\[
 \boxed{\quad
 \int_\tau^R\|L P_rF\|_{L^1(\mu)}dr
 \le\sqrt{8\log2}\,A
       \sqrt{mD\log(R/\tau)}
 \le C A m\sqrt{\log(1/m)\log(R/\tau)}.
 \quad}                                               \tag{PEV5}
\]

This bound needs neither a finite Fourier expansion nor a restriction
on how many oscillation scales the terminal function contains.
It controls the time integral of the spatial absolute generator
response. It does not control the sum of absolute individual jump
increments before their same-row integration.

## PEV3. Stable kernels satisfy the required derivative domination

For the isotropic stable semigroup on `R^d`, with Fourier multiplier
`exp(-r |xi|^sigma)`, `0<sigma<2`, its kernel satisfies

\[
       |r\partial_r p_r(y)|\le C_{d,\sigma}p_r(y).
                                                               \tag{PEV6}
\]

The exact primary-source check for this one input is Bonforte, Sire and
Vazquez, *Optimal Existence and Uniqueness Theory for the Fractional
Heat Equation*, arXiv:1606.00873v2, Section 2, page 4. The displayed
time-derivative ratio there is PEV6, with their `2s=sigma`; the paper
points to Proposition 2.1 of its reference [44] for the kernel estimate.
The accessible checked source is
<https://arxiv.org/pdf/1606.00873>, viewed 2026-11-03. Only this standard
kernel fact is imported; PEV1--5 and the applications below are derived
in this note. In the Cauchy case `sigma=1`, it follows immediately from
the explicit kernel `c_d r/(r^2+|y|^2)^((d+1)/2)`.

Periodizing the positive Euclidean kernel on a fixed torus retains
PEV6, because the absolute derivative of its positive sum is bounded
by the corresponding sum of absolute derivatives. The convergence
needed to differentiate follows from the stable kernel and derivative
tail bounds, also recorded in the same source. Normalizing Haar
measure changes both kernel sides by the same constant. Thus PEV1
holds on the torus with a structural `A`.

For an explicit proof of the only moment fact used next, the stable
kernel bound
`p_r(y)<=C r/(r^(1/sigma)+|y|)^(d+sigma)` gives, by splitting at
`|y|=r^(1/sigma)`,

\[
 \int |y|^\eta p_r(y)dy\le C r^{\eta/\sigma}
 \quad(0<\eta\le\eta_0<\sigma),                      \tag{PEV7}
\]

where `C` is uniform as eta decreases to zero. This statement is for
the Euclidean kernel; it also bounds periodic-function increments by
using their periodic extension and Euclidean displacement.

## PEV4. A terminal Holder modulus controls the final unresolved ages

Assume `F` is periodic and its extension satisfies

\[
       |F(x)-F(y)|\le |x-y|^\eta,
       \qquad 0<\eta\le\eta_0<\min(1,\sigma).
                                                               \tag{PEV8}
\]

Kernel cancellation, PEV6 and PEV7 imply

\[
 \|L P_rF\|_\infty
 \le\int|\partial_rp_r(y)|\,|F(x-y)-F(x)|dy
 \le C r^{\eta/\sigma-1}.
\]

Hence

\[
       \int_0^\tau\|L P_rF\|_1dr
                   \le{C\over\eta}\tau^{\eta/\sigma}.
                                                               \tag{PEV9}
\]

On the reference range `R=1`, choose
`tau=(m eta)^(sigma/eta)`, decreasing the allowed fixed eta range
if necessary so that `tau<1`. PEV5 and PEV9 prove

\[
 \boxed{\quad
 \int_0^1\|L P_rF\|_1dr
 \le C m\left[
  1+\sqrt{{\log(1/m)\log(1/(m\eta))\over\eta}}
                 \right].
 \quad}                                               \tag{PEV10}
\]

A fixed different upper reference time changes only structural
constants and harmless logarithms. The displayed estimate is an
upper bound; no optimality claim for its logarithmic factor is made.

For the sharp spatial modulus relevant to a terminal readout depending
only on x, put `eta=alpha/(1+sigma)`. If its normalized Haar mean obeys
`m<=C_0 alpha`, then PEV10 gives

\[
        \int_0^1\|L P_rF\|_1dr
                  \le C\sqrt{\alpha}\log(e/\alpha)
                           \longrightarrow0.          \tag{PEV11}
\]

To justify the uniform substitution when `m` is much smaller than
alpha, write `m=exp(-b)`. For small fixed alpha the functions
`exp(-b)sqrt(b(b+log(1/eta)))` and `exp(-b)` decrease once `b`
is larger than a fixed constant. Thus their maximum on
`0<m<=C_0 alpha` is bounded by their value at `C_0 alpha`, after
enlarging the structural constant for the remaining finite range.

## PEV5. Exact application to AWO's original observation law

Use the one-dimensional AWO setting: actual constant stable amplitude
`kappa`, different reference constant amplitude `a`, fixed horizon
`T=1`, initial position uniform on one spatial period and independent
of the actual velocity noise. Let the terminal payoff be `F(X_1)`,
with `0<=F<=1`. Write `h=1-t`. Its additive backward test is exactly

\[
 u(t,x,v)=P_{a h^{1+\sigma}/(1+\sigma)}F(x+h v).
                                                               \tag{PEV12}
\]

The normalization of the stable spatial generator is the same in
both amplitudes; a fixed Fourier normalization factor can be absorbed
in `a` and `kappa` throughout. The actual conditional uniformity of
`X_t` modulo the period is preserved even after conditioning on the
entire actual velocity path. Therefore AWO's exact change of clock
gives, on any final time segment whose maximal reference parameter is R,

\[
 E_{\kappa}\int |(\kappa-a)L_vu(t,Z_t)|dt
       ={ |\kappa-a|\over a}
           \int_0^R\|L P_rF\|_{L^1(\mu)}dr.          \tag{PEV13}
\]

Here the absolute value is outside the integrated velocity generator,
exactly as in AWO. The true kinetic receiving shift remains `(h w,w)`.
The original terminal mean is `E_kappa F(X_1)=m`, and the original
homogeneous backward profile has the same one-color `L1` mass `m`.

If this terminal payoff additionally satisfies the sharp spatial
alpha modulus and `m=O(alpha)`, PEV11--13 prove that its absolute
paired-defect work tends to zero at the displayed rate. This includes
terminal functions that take values close to one on rare sets: it
does not assume a globally small amplitude. Thus it rules out repairing
the AWO countercalibration merely by choosing a more complicated
positive periodic terminal function within this observation class.

## PEV6. The exact missing transfer

PEV13 uses the ACTUAL uniform conditional spatial law supplied by the
constant-row, uniform-phase construction. It is false as an asserted
identity for an arbitrary rough predictable original row. Moreover,
small terminal wrong-color mean under one such original law does not
identify the normalized Haar mean of its terminal field. The complete
sharp two-anchor MRP package supplies original-law `L1` fidelity, not
these two uniform-phase premises.

PEV therefore repairs neither HIE's coarse continuation-error response
nor VCS's new-law positive drift debt in the unrestricted problem.
Its value is to show that the strongest missing normalization is
substantive: the earlier one-color absolute-work counterexample does
not by itself calibrate the normalized sharp-family regime. A useful
next transfer would compare the actual occupation of the additive
test with an invariant observation measure whose positive terminal
wrong-color mass is already `O(alpha)`. No such comparison is claimed.

Sources: AWO `defect_absolute_work_lacunary_obstruction.md` for the exact
uniform-phase kinetic identity; MRP/HIE for the distinction between
original-law fidelity and an invariant spatial mean; the single stable
kernel derivative fact is checked in the primary source specified in
PEV3. All entropy, cutoff and calibration estimates are supplied above.
