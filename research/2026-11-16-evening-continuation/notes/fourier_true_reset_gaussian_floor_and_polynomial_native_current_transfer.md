# True resets give a polynomial Gaussian observation floor and native current transfer

**Identifier:** NGR26. **Version:** 1, frozen for independent audit.
**Date:** 2026-11-17. **Status:** actual native observation-floor and
current-transfer theorem. No residual-current sign or coarse-to-fine
communication closure is claimed.

GVT proved a logarithmic full-tail current transfer for general priors.
Here the genuine native product birth and true Student reset supply a
stronger, **polynomial** Gaussian-velocity observation floor. This turns
the current-transfer error into a positive power of native fidelity,
still averaging Gaussian variances all the way down to zero. The
observation itself is unchanged from VSA.

## 1. Actual law and exact hypotheses

Fix `0<sigma<2`, `m=d+sigma`, and the actual conservative natural law

\[
 X'=V,
 \qquad Q(t,x,v,w)=q(t,x,v,w)\frac{g(v+w)}{g(v)},
 \qquad g(v)=c_g\langle v\rangle^{-m},
\]
\[
 \lambda\le q\le\Lambda,
 \qquad q(t,x,v,-w)=q(t,x,v,w).                         \tag{NGR1}
\]

Use its canonical symmetric-principal-value convention, including the
natural drift. Assume the actual marked process contains the true
constant-rate channel

\[
 a_*(\Pi-\mathrm{Id}),\qquad
 \Pi f(x,v)=\int\eta(v')f(x,v')dv',
 \qquad \eta(v)=Z_g^{-1}g(v)^2,\quad a_*>0.            \tag{NGR2}
\]

The initial law at its genuine birth S is
`mu_{S,X}(dx) eta(v)dv`; no density of `mu_{S,X}` is required. Work on
`S<=t<=S+H`, with uniform actual low phase moments. In particular assume

\[
 \sup_{S\le t\le S+H}\mathbb E\langle X_t\rangle^{p_X}
                         \le M_X<\infty,
 \qquad p_X>0,                                         \tag{NGR3}
\]

and, for the transfer below, a sufficiently small positive actual moment
of both X and V. These are the ordinary native moment inputs. They are
not conditional velocity-density assumptions. The source is the law
of the ordinary true parents, and no reset intensity is accelerated.

Observe raw position through the Student kernel

\[
 k_\epsilon(y)=c_{d,p}\epsilon^{-d}
                       (1+|y|^2/\epsilon^2)^{-p},
 \qquad p>d/2,\quad 0<\epsilon\le1,
\]

and raw velocity through a Gaussian of covariance `b I_d`, `0<b<=1`.
Let

\[
 m_b(t,y,z)=\mathbb E[
       k_\epsilon(y-X_t)\gamma_b(z-V_t)].              \tag{NGR4}
\]

## 2. Uniform full-law small-jump event at the correct natural drift

For `0<r<=1`, the complete natural row satisfies

\[
 \sup_{t,x,v}\int_{|w|>r}Q(t,x,v,w)\nu(dw)
                                  \le C r^{-\sigma},
\]
\[
 \sup_{t,x,v}\int_{|w|\le r}|w|^2Q(t,x,v,w)\nu(dw)
                                  \le C r^{2-\sigma}.
                                                               \tag{NGR5}
\]

The large-radius part of the first bound is the complete rate estimate
ISC25; the remaining small marks have a bounded ground ratio. Crucially,
the small-radius drift is

\[
 b_r(t,x,v)
  =\operatorname{PV}\int_{|w|\le r}wQ(t,x,v,w)\nu(dw)
  =\int_{|w|\le r}wq(t,x,v,w)
          \left(\frac{g(v+w)}{g(v)}-1\right)\nu(dw),
\]
\[
 |b_r|\le Cr^{2-\sigma}.                              \tag{NGR6}
\]

The original evenness cancels the bare q part. An `O(1)` drift estimate
would be insufficient for the following clock when `sigma<1`.

Starting at any actual state, stop the decomposition at physical jumps
larger than `r/8`. The compensated small-jump martingale has expected
quadratic variation at most `C h r^(2-sigma)`. The probability of a
large jump before h is at most `C h r^(-sigma)`. Doob's L2 maximal
inequality, NGR6, and a union bound show that for one fixed sufficiently
small structural `c_0>0`,

\[
 h_r=c_0r^\sigma
 \quad\Longrightarrow\quad
 \mathbb P\left(\sup_{0\le s\le h}|V_{t+s}-V_t|
                        \le r/4\right)\ge3/4,
 \qquad 0\le h\le h_r.                                \tag{NGR7}
\]

The drift displacement is at most `C h_r r^(2-sigma)=C c_0 r^2`,
so it is smaller than the required fraction of r uniformly for
`0<r<=1`. Reduce `c_0` further so that the probability of a subsequent
true reset, at most `a_*h_r`, is at most `1/4`. Thus the same event
together with **no subsequent marked reset** has probability at least
`1/2`.

This argument uses the full actual law. It does not assert a favorable
drift for a residual row obtained by conditioning on no resets.

## 3. A polynomial Gaussian observation floor

There is a structural positive constant, also depending on the fixed
moment bound in NGR3 and H, such that

\[
 \boxed{\quad
 m_b(t,y,z)\ge
 c\,b^{\sigma/2}\epsilon^{2p-d}
       \langle y\rangle^{-2p}
       \langle z\rangle^{-(2m+2p)},
 \qquad S\le t\le S+H.\quad}                          \tag{NGR8}
\]

Here is the complete actual-law argument. Set `r=sqrt(b)` and
`h_b=c_0 b^(sigma/2)`. Choose `R_0` so that every actual parent spatial
law in the strip puts at least half its mass in `|X|<=R_0`, using
NGR3. Suppose first that `t-S>=h_b`. Count true resets at times

\[
 s\in[t-h_b,t-h_b/2]
\]

whose parent satisfies `|X_s|<=R_0`, whose receiver velocity lies in
`B_(r/4)(z)`, and whose actual postreset continuation has the NGR7 good
event and no later true reset through t. At most one counted reset
exists on each path, because it must be the last marked reset before t.
Thus its weighted expected count is a lower bound for the output
density in NGR4.

True reset compensation uses exactly the incoming product receiver
of the ordinary parents. The probability of the velocity choice is
at least

\[
 \int_{B_{r/4}(z)}\eta(v')dv'
                           \ge c r^d\langle z\rangle^{-2m}.
                                                               \tag{NGR9}
\]

Uniformly from every such actual receiver, the conditional future good
event with no later reset has probability at least `1/2`. On that event

\[
 |V_t-z|\le r/2,
 \qquad |X_t|\le R_0+h_b(|z|+r/2)\le C\langle z\rangle.
\]

Consequently

\[
 \gamma_b(z-V_t)\ge c b^{-d/2},\qquad
 k_\epsilon(y-X_t)
     \ge c\epsilon^{2p-d}
             \langle y\rangle^{-2p}\langle z\rangle^{-2p}.
                                                               \tag{NGR10}
\]

Multiplying the parent mass, reset rate `a_*`, time interval length
`h_b/2`, NGR9, the future probability, and NGR10 proves NGR8. The
factor `r^d` cancels the Gaussian height `b^(-d/2)`.

This is compensation of actual last-reset events with their actual
conditional futures. It is not an instantaneous fresh energy estimate
and does not condition the ordinary parent law on survival.

If `t-S<h_b`, start directly with the genuine product seed. Restrict
its X to the same compact mass set and its velocity to `B_(r/4)(z)`;
then use NGR7 over the shorter actual continuation. This gives the
same lower bound without the factor `h_b`, hence the weaker common
bound NGR8 as well. The endpoint `t=S` is included directly.

The same floor holds for a positive probability mixture of such
product-born continuations when the displayed moments are uniform.
In particular it applies to the actual recent mild mixture whenever
the native uniform moments of every fresh product continuation have
been retained. It does not automatically pass to a killed submeasure;
its removed mass must then be accounted for separately.

## 4. A low moment of the complete kernel-generator output

Choose

\[
 0<\kappa<\min\{1,\sigma,2p-d,2-\sigma\},
 \qquad
 \sup_t\mathbb E[
       \langle X_t\rangle^\kappa+\langle V_t\rangle^\kappa]
                         \le M_\kappa.                \tag{NGR11}
\]

Let the positive output measure of the absolute kernel generator be

\[
 \mathfrak M_b(y,z)=
     \mathbb E\left|L_Q^v
             [k_\epsilon(y-X)\gamma_b(z-V)]\right|.
\]

Then, uniformly for `epsilon,b<=1`,

\[
 \int[\langle y\rangle^\kappa+\langle z\rangle^\kappa]
                           \mathfrak M_b(y,z)dy\,dz
                              \le C b^{-\sigma/2}.     \tag{NGR12}
\]

For small original even marks use the paired Gaussian second
difference and its broader-Gaussian bound from GVT9. For the natural
small correction use its two first-order factors, as in GVT11.
Their integrated output moments are bounded by the actual phase
kappa-moment, the Gaussian moment, and the Student position-noise
kappa-moment; the last is finite because `kappa<2p-d`.

For complete large receiving marks one needs, and has,

\[
 \int_{|w|>1}Q(v,w)\langle v+w\rangle^\kappa\nu(dw)
                                  \le C\langle v\rangle^\kappa.
                                                               \tag{NGR13}
\]

For large v split at `|w|=|v|/2`. Below it the ground ratio is bounded
and the receiver moment is comparable to `<v>^kappa`. Above it,
`|w|^(-m)<=C<v>^(-m)` cancels the sender factor, and the remaining
integral of `<v+w>^(kappa-m)` is finite because `kappa<sigma`.
Bounded v is immediate. The parent-kernel term uses the uniform
large outgoing rate. This proves NGR12 with every receiving tail
still present. No second velocity moment is required.

Subtracting the true marked reset from the full operator preserves
NGR12 by the triangle inequality, since its fixed Student receiver
has the required kappa-moment. Its exact residual drift must still
be used; no residual lower stable row is asserted.

## 5. Polynomial same-prior current continuity

Use GVT's notation for two bounded labels F,G on this same actual prior,
and let `e=E|F-G|<=1`. Their posterior difference satisfies the pointwise
bound

\[
 |p_F-p_G|(y,z)
 \le C e\,\epsilon^{-2p}b^{-m/2}
       \langle y\rangle^{2p}\langle z\rangle^{2m+2p},   \tag{NGR14}
\]

as well as the bound by one. Indeed the numerator is at most
`C e epsilon^(-d)b^(-d/2)` and NGR8 supplies the denominator.

Define

\[
 A=4p+2m,\qquad
 \alpha=\frac{\kappa}{A+\kappa}>0,
 \qquad
 \zeta=\frac\sigma2+\frac{\alpha m}{2}<1.              \tag{NGR15}
\]

The last strict inequality follows from NGR11: `alpha m<kappa/2`
and `kappa<2-sigma` suffice. The complete frozen-label currents obey

\[
 \boxed{\quad
 |\mathcal C_b^Q(F)-\mathcal C_b^Q(G)|
       \le C e^\alpha\epsilon^{-2p\alpha}b^{-\zeta}.
 \quad}                                                        \tag{NGR16}
\]

To check it, use the envelope difference
`2|F-G|+2|p_F-p_G|` in GVT1. The label-error part costs
`C b^(-sigma/2)e`. For the posterior part restrict first to
`|y|+|z|<=R`, `R>=1`. Equations NGR12 and NGR14 bound this part by

\[
 Cb^{-\sigma/2}
       [e\epsilon^{-2p}b^{-m/2}R^A+R^{-\kappa}].
\]

Optimize R when the bracket's first prefactor is below one; when it
is above one use the bounded-loss mass estimate directly. In both
cases the result is
`C b^(-sigma/2)(e epsilon^(-2p)b^(-m/2))^alpha`, which is NGR16.
The first label-error term is smaller. This proof uses the actual
reset-induced denominator floor, not a static Gaussian floor of size
`exp(-C/b)`.

The same conclusion holds for the exactly extracted residual velocity
operator, by the last observation of Section 4.

## 6. Zero-floor variance averaging and actual native work

Because `zeta<1`, NGR16 integrates all the way to zero:

\[
 \left|\frac1B\int_0^B
       [\mathcal C_b^Q(F)-\mathcal C_b^Q(G)]db\right|
       \le C e^\alpha\epsilon^{-2p\alpha}B^{-\zeta},
 \qquad 0<B\le1.                                      \tag{NGR17}
\]

For the same native birth/time average, assume
`integral E|I-U| dt <= C delta`, with the actual bounded harmonic U.
Concavity of `e^alpha` and the unchanged finite birth/time measure give
the corresponding integrated error

\[
 C_H\delta^\alpha\epsilon^{-2p\alpha}B^{-\zeta}.        \tag{NGR18}
\]

The exact live correction is still `2 A_Q-W_Q`, as in LCS4/GVT18.
The full native ordinary work and GVT19--20 give the complete transfer
error

\[
 \boxed{\quad
 C_H\delta^\alpha\epsilon^{-2p\alpha}B^{-\zeta}
       +C_HB^{-\sigma/4}\sqrt\delta+C\delta.
 \quad}                                                        \tag{NGR19}
\]

For a recent population replace its work input by the actual larger
budget, e.g. `C delta/h`, rather than treating it as an ordinary law.
The immutable current is evaluated in the same population, with the
same label, same full row, same source, and same future field. No
fresh-receiver trace is used.

In VSA's choice `B=c_*epsilon^2`, the first term in NGR19 is

\[
 C\delta^\alpha
       \epsilon^{-[\sigma+\alpha(2p+m)]}.             \tag{NGR20}
\]

Hence a sufficiently small positive polynomial choice
`epsilon=delta^s`, with

\[
 0<s<\frac{\alpha}{\sigma+\alpha(2p+m)},
\]

pays the current transfer and its work correction. This is only a
schedule for a proved transfer error. It does not pay VSA's moving
observation derivatives, prove a positive birth face at that shrinking
raw-position scale, or sign the residual physical current.

## 7. Provenance and exact distinction from prior floor obstructions

* VSA26 v1, blob `00dcd96b05902b1d29efdff39286fe677b237974`, supplies
  the unchanged raw Student-X / revealed Gaussian-V observation and
  ordinary self-reset geometry.
* GVT26 v1,
  `fourier_gaussian_variance_average_full_current_native_transfer.md`,
  blob `68f3775202c341bca1b689e84ff8130c87acdef1`, proves the general
  full-tail Gaussian current bounds and exact native live correction.
  NGR improves its prior-independent logarithmic modulus using the
  actual reset/birth chronology.
* ISC26 v2, blob `ab9184e622f2b62cfdedd174beec4cf1219866db`, supplies
  the canonical ground decomposition and complete large-rate estimate.
* NLA v2, blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, supplies
  the true marked Student reset, ordinary product births, exact source
  compensation, and actual low moments. Native moments may also be
  checked from the ground weight `1/g` and `X'=V`; no velocity density
  is needed.

NGR8 is a floor for a **noisy raw-position** observation. It is not a
pointwise floor for `V|X`, an open-region conditional Gram bound, or a
phase density. The Student position convolution costs the explicit
factor `epsilon^(2p-d)` and the extra velocity tail in NGR8. Thus the
ECP/FAM/RVP conditional-floor and conditional-density limitations do
not contradict it.

The small-jump and last-reset proof is elementary actual-law
probability. The scoped contribution here is its quantitative use in
a polynomial Gaussian observation floor and a zero-variance native
current transfer. The parent independently checked the mechanism and
emphasized the small-radius canonical drift and the no-subsequent-reset
event; these are retained explicitly in Sections 2--3. A separate
written audit is required before checked status.
