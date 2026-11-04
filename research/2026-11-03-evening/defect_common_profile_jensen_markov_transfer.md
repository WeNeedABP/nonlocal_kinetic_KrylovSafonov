# Common-profile budgets transfer through the finite-rate Markov mimic

Date: 2026-11-04. Author: `/root/defect`.
Status: complete auxiliary bridge; independent audit requested.
Abbreviation: JMT.

CFB's common-feedback law preserves all UNCOLORED one-time marginals.
This provides a second route to opposite-tag fidelity when a common
classical profile has small drift on the completed law: transfer its
uncolored drift and energy budgets and reconstruct fidelity from the
same tagged initial data. No likelihood action is needed for that
argument. The required new-law profile drift remains unpaid for the
general SOC completion of a sharp family.

## JMT1. Exact law and finite-rate realization

Use the CFB hypothesis: an existing tagged law Q has actual row

\[
 k_t(\omega,w)=a_0(t,w)+b_t(\omega,w),\qquad
 0\le b_t\le B1_S(w),\qquad\nu(S)<\infty,             \tag{JMT1}
\]

where a_0 is deterministic, even, and between fixed positive stable
bounds. The complete row is even and uniformly bounded. The symmetric
set S may be unbounded, as in SOC's `S={|w|>r}`; only its finite nu
mass is needed. All the original kinetic and drift conventions of
CFB are retained.

Let `mu_t=Law_Q(Z_t)` be the UNCOLORED marginal, and define the common
phase-conditional multiplier

\[
 \bar k(t,z,w)=E_Q[k_t(\omega,w)\mid Z_t=z].          \tag{JMT2}
\]

Use the time/state/mark Radon--Nikodym construction and bounded even
versions from CFB. This is exactly CFB's arithmetic average of its
two tagwise rows. The additive baseline plus finite-proposal recursion
constructs a genuine common-feedback Markov law P^c, started with the
SAME JOINT law of `(I,Z_0)` as Q, and thereafter reading only current
time and phase in its row.

Then

\[
                         \operatorname{Law}_{P^c}(Z_t)=\mu_t
                         \quad\text{for every }0\le t\le T.
                                                        \tag{JMT3}
\]

To prove it, average Q's actual jump formula conditionally on its
current phase. The resulting forward equation has the row bar k.
Apply CFB5--6 to its finite bounded perturbation of the additive
baseline. The total-variation Duhamel/Gronwall uniqueness identifies
its one-time measures with the literal common-feedback construction.
The two tagwise marginal curves need not agree after this change;
JMT3 concerns only their sum. No equality of full path laws is asserted.

## JMT2. Jensen transfers an actual classical-profile drift budget

Let `g(t,x,v)` be one common bounded classical profile with `0<=g<=1`.
Assume its actual localized jump formulas are valid under the laws in
question; bounded C1 time/space and C2 velocity derivatives suffice,
and local versions with the usual full-tail/localization bounds are
also allowed. All full receiving values are retained. Put

\[
 d_g(t,\omega)=Tg(t,Z_t)+L_{k_t(\omega)}g(t,Z_t),
 \qquad
 \bar d_g(t,z)=Tg(t,z)+L_{\bar k(t,z)}g(t,z),         \tag{JMT4}
\]

using the forward actual-law sign `X'=V`. Suppose

\[
             D_g=E_Q\int_0^T|d_g(t,\omega)|dt<\infty.
                                                        \tag{JMT5}
\]

Linearity of the full generator and conditional expectation imply

\[
 \bar d_g(t,Z_t)=E_Q[d_g(t,\omega)\mid Z_t]
                             \quad dt\otimes Q\text{-a.e.}
\]

and therefore, by Jensen and JMT3,

\[
 \boxed{\quad
 E_{P^c}\int_0^T|\bar d_g(t,Z_t)|dt
       =\int_0^T\int|\bar d_g|\,d\mu_tdt\le D_g.
 \quad}                                                 \tag{JMT6}
\]

For example, one may first truncate the mark integral symmetrically,
take conditional expectation, and pass using the profile's integrable
absolute centered difference. The conditional-mean identity is not
an interchange of a generator with a rough conditional posterior.
The test g remains the SAME deterministic classical function.

This transfers a first expected total-variation budget of an
absolutely continuous drift. It does not transfer the second moment
of a pathwise accumulated drift, whose two-time law is not preserved.
Nor does it automatically transfer an unspecified singular continuous
clipping source. The smooth-profile condition, or the explicit smooth
regularization in JMT5 below, is essential to this use of Jensen.

## JMT3. Energies and uncolored receiving budgets transfer exactly

Define the actual jump energy

\[
 \Gamma_k g(t,z)=\int|g(t,x,v+w)-g(t,x,v)|^2k(w)\nu(dw).
\]

Its dependence on the row is linear and its integrand is nonnegative.
Thus conditional expectation, Tonelli, and JMT3 give

\[
 \boxed{\quad
 E_{P^c}\int_0^T\Gamma_{\bar k}g(t,Z_t)dt
                       =E_Q\int_0^T\Gamma_{k_t}g(t,Z_t)dt.
 \quad}                                                 \tag{JMT7}
\]

The same equality holds for every deterministic nonnegative receiving
integrand multiplied linearly by k. A deterministic unweighted
absolute-curvature function also has identical expected occupation
under the two laws. In particular

\[
 E_{P^c}\int_0^T\int|\delta_w^2g(t,Z_t)|\nu(dw)dt
                  =E_Q\int_0^T\int|\delta_w^2g(t,Z_t)|\nu(dw)dt.
                                                        \tag{JMT8}
\]

These are uncolored statements. An integrand depending explicitly on
the immutable I is not transferred merely by JMT3; its fidelity is
rebuilt next rather than assumed.

## JMT4. Rebuild opposite-tag fidelity from the common profile

Let

\[
                     e_0=E_Q|g(0,Z_0)-I|.
\]

The same number is the initial loss under P^c. For a fixed binary I,
`|g-I|=I+(1-2I)g` is linear in g. The actual jump formula under P^c,
with its transferred absolute drift budget, gives at every bounded
stopping time rho<=T

\[
 \boxed{\quad
 E_{P^c}|g(\rho,Z_\rho)-I|\le e_0+D_g.
 \quad}                                                 \tag{JMT9}
\]

The tag belongs to the initial filtration, so the martingale part
still has zero expectation after multiplication by `1-2I`. A bounded
profile and an integrable total drift make the localized martingale
uniformly integrable for this stopped identity. Alternatively one
can localize, use JMT6, and pass by boundedness of g.

Stopping at the first wrong-label excursion and integrating its
tail also yields

\[
 P^c\left(\sup_{t\le T}|g(t,Z_t)-I|>\varepsilon\right)
                       \le\min\{1,(e_0+D_g)/\varepsilon\}.
                                                        \tag{JMT10}
\]

This conclusion does not compare the old and new tagged path laws
in total variation and needs no finite CFB action. AFC's examples
are consistent with it: they have small fixed O(T) profile drift
on their completed laws even though the prescribed full path action
diverges.

If a stopping region is used, its new-law stopped occupation is
bounded by the new-law conservative occupation, so the displayed
GLOBAL nonnegative budget is still a legitimate upper bound. One
must not replace a new stopped occupation by an old stopped one
without such a global domination or an additional argument.

## JMT5. A smooth bounded transform of a common raw profile

For the sharp package the natural bounded color can be a nonsmooth
clip of a classical raw U. Here is an explicit sufficient substitute
that stays within JMT2's justified interface.

Suppose U is common and classical and its actual Q jump formula has
absolutely continuous drift d_U, with

\[
 D_U=E_Q\int_0^T|d_U|dt<\infty,\qquad
 E_U=E_Q\int_0^T\Gamma_{k_t}U(t,Z_t)dt<\infty.       \tag{JMT11}
\]

Choose a smooth mollification psi_epsilon of the scalar clipping
function `z -> min(1,max(0,z))`, with

\[
 0\le\psi_\varepsilon\le1,\quad
 |\psi_\varepsilon'|\le1,\quad
 |\psi_\varepsilon''|\le C/\varepsilon,\quad
 |\psi_\varepsilon-\operatorname{clip}|\le C\varepsilon.
                                                        \tag{JMT12}
\]

The composition `g=psi_epsilon(U)` is one common bounded classical
profile. Its exact jump chain formula and Taylor's remainder give

\[
 |d_g|\le|d_U|+\frac C\varepsilon\Gamma_{k_t}U,
                  \qquad D_g\le D_U+CE_U/\varepsilon.
                                                        \tag{JMT13}
\]

At the initial anchors,

\[
 E|g(0,Z_0)-I|
       \le E|\operatorname{clip}U(0,Z_0)-I|+C\varepsilon.
\]

Applying JMT9 therefore reconstructs common-feedback fidelity with
error

\[
 e_{0,\rm clip}+D_U+C\varepsilon+CE_U/\varepsilon.
                                                        \tag{JMT14}
\]

When E_U is small, taking epsilon of order sqrt(E_U) gives
`e_(0,clip)+D_U+C sqrt(E_U)`. Zero E_U is read by sending epsilon to
zero. The transform also satisfies `Gamma g<=Gamma U`, so its energy
transfer is paid. All U budgets in this statement belong to Q, the
law being Markovized. No original-law budget is inserted after a
completion without verification.

## JMT6. The resulting alternative closing gate

For balanced tags, compact initial phases and a fixed positive time
range, SOC's common-feedback communication bound gives

\[
 E_{P^c}|g(T,Z_T)-I|\ge c(1+M)^{-2(1+\sigma)}.
\]

Combined with JMT9, this is the direct criterion

\[
 \boxed{\qquad
                   e_0+D_g\ge c(1+M)^{-2(1+\sigma)}.
 \qquad}                                                 \tag{JMT15}
\]

For the small-only completion with `M<=C r^(-sigma)`, the right side
is at least `c r^(2sigma(1+sigma))`. With sufficiently close coupled
initial anchors, CFB17 alternatively gives

\[
 1-2(e_0+D_g)
     \le C_\gamma m_\gamma[T^{-\gamma/\sigma}+M^{\gamma/\sigma}].
                                                        \tag{JMT16}
\]

Thus a paid common-profile drift on the completed law can replace
the likelihood action completely. For a smooth clipping transform,
JMT14 supplies the corresponding drift/energy version.

The missing premise is concrete: SOC keeps the old hidden row above
r while its physical state changes. Original sharp-field energy or
drift at the OLD state does not automatically give JMT11 at the new
state. Even if the old row was a common original state feedback, its
values at old and new phases need not be close. Conversely, source
and energy already proved on a genuinely constructed new law are
enough for JMT and must be used there, with no additional KL payment.

## Scope and provenance

CFB, frozen `1117cb9c7606cb67a7e2d1c282634a66c776588b`, supplies
finite-rate Markov realization and uniqueness. SOC,
`defect_small_only_common_feedback_criterion.md`, supplies the
explicit polynomial communication component. MRA's forward-vector
observation is consistent with JMT3 but does not itself identify
colored path laws. The source/energy transfer and fidelity rebuilding
above are proved directly, without HHC's classical-semigroup interface.

JMT does not extend arbitrary rough infinite-activity Markovization,
transfer singular unverified clipping clocks, or establish the new-law
sharp-profile drift needed in SOC. It records a useful alternative to
paying the much stronger whole-path likelihood action. The exact
unrestricted target remains unresolved.
