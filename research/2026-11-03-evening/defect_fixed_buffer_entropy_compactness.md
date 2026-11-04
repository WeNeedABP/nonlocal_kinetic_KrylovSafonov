# The fixed-buffer signed entropy defect survives exact actual-law compactness

Date: 2026-11-04. Author: `/root/defect`.
Status: complete auxiliary compactness statement; independent audit requested.
Abbreviation: FBC. This freezes the genuinely bounded residual left by
CTE. It does not prove that residual is nonpositive.

The last section checks a tempting finite-factor shortcut: the smooth
response can be approximated by a finite-factor row on the SAME actual
occupation, but that operation does not make the row an actual new
compensator. The already proved HHC/PEA theory cannot be invoked across
that missing change of population.

## FBC1. Data and fixed parameters

Take a sequence `alpha_n ->0` of original MRP laws P_n, or of TSC's own
laws Q_n, with their SAME normalized common profiles and compact
two-anchor initial data. Keep the bit I_n in the initial filtration.
All actual rows are even in w and lie in one fixed interval `[k_-,k_+]`.
The actual processes have `X'=V`, no continuous velocity martingale,
zero symmetric-truncation drift, and the stable compensator.

Fix CTE's parameters in the stated order:

1. a deterministic terminal buffer `J=[T_0,T_1]` and a desired error;
2. `delta>0` and then `0<h_0<T_0/2`, with
   `ell_0=h_0^((1+sigma)/sigma)`;
3. only then the sequence alpha_n sufficiently small that
   `alpha_n log(1/(2ell_0))<=1+sigma`.

The constants below may depend on h_0 and delta. They are independent
of n. At this fixed ell_0 the actual copy risk is bounded by the small
chosen CTE modulus; it does NOT tend to zero just because alpha_n does.

Let `tau_n in J` be CTE's deterministic selected times. Its terminal
test is

\[
 p_{n,i}(t,y)=E_n[1_{I_n=i}g_{2\ell_0}(y-X_t^n)],\qquad
 b_n(t,y)=\frac{p_{n,1}(t,y)}{p_{n,0}(t,y)+p_{n,1}(t,y)},
\]

\[
                 F_n=g_{\ell_0}*b_n(\tau_n,\cdot).
                                                        \tag{FBC1}
\]

For each n let a_n(t,w) be any deterministic even reference in a fixed
positive interval `[a_-,a_+]`, and let u_n be its backward additive
continuation of F_n up to tau_n. It may be the entropy-selected
reference. Two label-specific references are also allowed, using the
same construction separately with a finite extra index.

## FBC2. Actual path/control extraction, with the bit retained

On the fixed horizon the actual stable upper bound and compact initial
data give, for one fixed `0<beta<min(1,sigma)`,

\[
 \sup_n E_n\sup_{t\le T_*}(1+|X_t^n|+|V_t^n|)^\beta<\infty.
                                                        \tag{FBC2}
\]

The usual conditional stable increment bound gives Aldous tightness
for V_n; X_n is its transport integral. Retain the relaxed control
measure with time marginal dt on the compact weak-star control space

\[
 \mathcal U=\{k\in L^\infty(m):k_-\le k\le k_+,
                          \ k(w)=k(-w)\},\qquad
 m(dw)=(1\wedge|w|^2)|w|^{-d-\sigma}dw.                 \tag{FBC3}
\]

Here k_- in the inequalities denotes the fixed lower bound, not a
negative part. The reference measure m is finite and its L1 space is
separable, so this bounded weak-star space is compact metrizable.

Pass to a subsequence on which `(I_n,X_n,V_n,control_n)` converges in
the established MRP/OLU joint path/control topology and `tau_n -> tau
in J`. The limiting law retains the initial bit and the kinetic
characteristics. Its relaxed control has a predictable even barycenter
k in `[k_-,k_+]`; this is an actual history-dependent compensator.
No common Markov transition semigroup is asserted.

The source/control passage is precisely MRP4/OLU3: normalized second
differences of smooth phase tests are continuous in phase in L1(m),
and actual controls pair linearly with them. The small-jump second
moments below radius r are at most `C r^(2-sigma)`, which exclude an
extra continuous velocity covariance. Fixed deterministic jumps also
have probability zero. X is continuous; its coordinate paths converge
uniformly on compact time intervals under a Skorokhod realization.

The original spatial-tag conclusion OLU4, or its own-law TSC/UCT
counterpart, still gives one Borel limiting bit function

\[
                     I=\chi(t,X_t)\quad dt\otimes P\hbox{-a.e.}
                                                        \tag{FBC4}
\]

This conclusion uses the trace bounds at every fixed observation scale
before sending that scale to zero. It is not inferred from the one
fixed-ell_0 posterior in FBC1.

## FBC3. Uniform temporal convergence of the Gaussian posterior

At every derivative order m, the translated Gaussian derivative is
bounded and Lipschitz. For `0<beta<=1`,

\[
 \begin{aligned}
 |D_y^mp_{n,i}(t,y)-D_y^mp_{n,i}(s,y)|
 &\le C_{m,\ell_0}E_n\min\{1,|X_t^n-X_s^n|\}\\
 &\le C_{m,\ell_0}|t-s|^\beta
                        E_n\sup_{r\le T_*}|V_r^n|^\beta
 \le C_{m,\ell_0}|t-s|^\beta.
 \end{aligned}                                         \tag{FBC5}
\]

Thus no first velocity moment is needed, including when sigma<=1.
Weak convergence of the tagged position laws at each fixed time and
Arzela--Ascoli imply

\[
 p_{n,i}\longrightarrow
 p_i(t,y):=E[1_{I=i}g_{2\ell_0}(y-X_t)]
 \quad\hbox{in }C_tC_y^m\hbox{ locally, for every }m.    \tag{FBC6}
\]

The notation means uniform convergence on compact time/space sets of
all displayed spatial derivatives. The total limiting Gaussian density
p_0+p_1 is strictly positive and continuous. Its minimum on each compact
time/space set is positive. Quotients therefore give the same local
convergence for b_n and all spatial derivatives to

\[
                    b(t,y)=p_1(t,y)/(p_0(t,y)+p_1(t,y)).
                                                        \tag{FBC7}
\]

Since `0<=b_n<=1`, the Gaussian convolution in FBC1 has globally uniform
derivative bounds, even though the unsmoothed ratio's global derivatives
need not have such bounds:

\[
 \|D_x^mF_n\|_\infty\le\|D^mg_{\ell_0}\|_1
                          \le C_m\ell_0^{-m}.
                                                        \tag{FBC8}
\]

Local convergence of b_n, uniform Gaussian tails, and tau_n->tau now
give

\[
             F_n\to F:=g_{\ell_0}*b(\tau,\cdot)
                       \quad\hbox{in }C^m_{\rm loc}
                       \hbox{ for every }m.            \tag{FBC9}
\]

At tau_n, tagged Gaussian densities also converge in L1: their masses
converge and their pointwise limits are the densities at tau. Scheffe's
lemma gives this directly. The Lipschitz perspective
`H(p_0,p_1)=p_0p_1/(p_0+p_1)` therefore shows

\[
 \mathcal R_{2\ell_0}^{,n}(\tau_n)
                     \to\mathcal R_{2\ell_0}(\tau).
                                                        \tag{FBC10}
\]

Consequently the selected fixed-scale risk bound survives, with its
nonzero possible residual `C omega(log(1/(2ell_0)))` intact.

## FBC4. Reference weak-star compactness and strong smooth continuation

Extend every a_n beyond tau_n by one admitted fixed row. Weak-star
compactness in `L^infinity(dt m(dw))` yields a deterministic even
limit a in `[a_-,a_+]`. For a fixed t<tau and frequency xi, the additive
spatial noise has characteristic exponent

\[
 \Psi_n(t,\xi)=\int_t^{\tau_n}\int
       [1-\cos((\tau_n-s)w\cdot\xi)]a_n(s,w)\nu(dw)ds.
                                                        \tag{FBC11}
\]

The normalized bracketed test converges in `L1(dt m)` when tau_n->tau:
it is dominated by `C_(xi,T_*) (1 wedge |w|^2)` before normalization.
Weak-star convergence of a_n therefore gives the limiting exponent
with a and tau. The associated reference noise laws converge weakly.

FBC9, boundedness of F_n, and tightness of those additive noise laws
then imply pointwise convergence to

\[
 u(t,x,v)=E_aF\left(x+(\tau-t)v+
                         \int_t^\tau(\tau-s)dL_s^a\right).
                                                        \tag{FBC12}
\]

All phase derivatives converge as well. Indeed every v derivative
contributes a factor tau_n-t and an x derivative of F_n, and FBC8
gives global dominating bounds for those derivatives. The material
identity

\[
                  (\partial_t+v\cdot\nabla_x)u_n=-L_{a_n}u_n
                                                        \tag{FBC13}
\]

gives local temporal equicontinuity of the phase derivatives. Its
generator is bounded by `C (tau_n-t)^sigma ell_0^(-sigma)`; commuting
phase derivatives introduces only other derivatives already bounded
in FBC8. Thus, for every compact preterminal strip, in particular on
`0<=t<=tau-h_0/2` eventually,

\[
                   u_n\to u\quad\hbox{locally uniformly in time
                   and in phase }C^m,
                                                        \tag{FBC14}
\]

for every finite m. Measurability of a_n in time causes no difficulty:
the material identities hold almost everywhere and give absolute
continuity with these uniform bounds. No coefficient derivative or
pathwise conditioning on the reference's future is used.

## FBC5. The deterministic reference pairs with a STRONG actual weight

Write phi_i for CTE's fixed delta logarithm and define

\[
 A_n(t,w)=\frac12E_n\big[
       \phi_{I_n}'(u_n(t,Z_t^n))\delta_w^2u_n(t,Z_t^n)\big].
                                                        \tag{FBC15}
\]

On the fixed buffered time interval every integrand is bounded by

\[
             C_{h_0,\delta,T_*}\min\{|w|^2,1\}.
                                                        \tag{FBC16}
\]

Under the joint path representation, Z_n(t)->Z(t) for almost every
physical time, and the retained discrete labels converge. FBC14 gives
pointwise convergence of the integrand for those times and each fixed
w. Dominated convergence, first on the probability space and then in
`dt nu(dw)`, proves

\[
 A_n\longrightarrow A(t,w):=\frac12E[
        \phi_I'(u(t,Z_t))\delta_w^2u(t,Z_t)]
                 \quad\hbox{strongly in }L^1(dt\,\nu).
                                                        \tag{FBC17}
\]

Uniform boundedness also pays the small change of the upper time
endpoint from tau_n-h_0 to tau-h_0. Therefore

\[
 \int_0^{\tau_n-h_0}\int a_n(t,w)A_n(t,w)\nu(dw)dt
         \longrightarrow
 \int_0^{\tau-h_0}\int a(t,w)A(t,w)\nu(dw)dt.
                                                        \tag{FBC18}
\]

For the second part of this pairing, the fixed function A divided by
`1 wedge |w|^2` is an L1 test for weak-star convergence. FBC17 handles
the remaining difference against the bounded a_n. There is no weak
times weak product in this step.

If the finite-alpha selector was formed with CEP's pre-color c_n rather
than I_n, it has the same limit: `Phi_u(c_n,u_n)-phi_(I_n)'(u_n)` is at
most `C_delta|c_n-I_n|`, whose actual mean is O(alpha_n). Together with
FBC16 this gives an O(alpha_n) L1 error at fixed h_0,delta. On this
buffer no unbounded mixed-energy estimate is needed merely to replace
the color by its immutable label.

## FBC6. The actual controlled entropy response passes on its OWN law

In the notation of CTE, the full excess can be written without splitting
first increments:

\[
 \mathfrak e_n(t)
   =E_n[\phi_{I_n}'(u_n)L_{a_n}u_n
                         -L_{k_n}\phi_{I_n}(u_n)].
                                                        \tag{FBC19}
\]

For fixed u the second functional

\[
 (t,z,i,k)\longmapsto
    \frac12\int\delta_w^2[\phi_i(u(t,\cdot))](z)k(w)\nu(dw)
                                                        \tag{FBC20}
\]

is bounded and jointly continuous in the buffered time/phase variables
and the weak-star control. The normalized second response is continuous
in L1(m), with the same `min(|w|^2,1)` majorant as FBC16. FBC14 makes
the corresponding n-dependent functional converge locally uniformly;
boundedness and actual compact containment remove phase localization.
The standard relaxed-control integral passage in MRP/OLU therefore
applies to this actual-row term. Linearity in k identifies its limit
with the predictable barycenter row from FBC2.

Combining that passage with FBC18 gives the exact convergence

\[
 \boxed{\quad
 \int_0^{\tau_n-h_0}\mathfrak e_n(t)dt
       \longrightarrow
 \int_0^{\tau-h_0}
       E[\phi_I'(u)L_a u-L_k\phi_I(u)]dt.
 \quad}                                                 \tag{FBC21}
\]

This is convergence of the full signed entropy excess. Its positive
receiving Bregman heat has not been omitted. CTE's positive lower bound
for the buffered integral therefore survives on a genuine limiting
actual law, with a common smooth terminal F obtained from that law's
fixed-scale terminal posterior. No concentration at the last physical
time or at arbitrarily small marks can hide in this limit passage.

If a_n was an entropy-minimizing selector, its selection also passes.
For every deterministic admissible b the inequality
`integral (a_n-b)A_n<=0` passes by FBC17--18. Localize the test in
(t,w) to conclude that a minimizes `a A` almost everywhere: it equals
the lower endpoint when A>0 and the upper endpoint when A<0. The same
proof applies branch by branch to the optional labelwise selector.

## FBC7. Smooth response approximation is NOT an actual factorized law

This section checks a possible next move rather than assuming it.
For the fixed u in FBC21, every required centered response

\[
 H_i(t,z,w)=\delta_w^2[\phi_i(u(t,\cdot))](z)/2
                                                        \tag{FBC22}
\]

is even in w, bounded by `C min(|w|^2,1)`, and globally Lipschitz in w,
with constants fixed by h_0,delta and the global bounds in FBC8.

Choose `0<r<1<R`, partition `r<=|w|<=R` into finitely many EVEN cells
E_j of diameter at most mesh in the quotient w~−w, and replace k on
each cell by its actual history's nu-average:

\[
 \bar k_j(t,\omega)=\nu(E_j)^{-1}\int_{E_j}k_t(\omega,w)\nu(dw),
 \quad
 k^{\rm fin}_t(\omega,w)=\bar k_j(t,\omega)\quad(w\in E_j).
                                                        \tag{FBC23}
\]

Outside that annulus use any fixed admitted constant. Every cell has
positive finite measure. The new row is predictable and even, keeps
the same bounds, and has a finite Hilbert factorization by its finitely
many cell indicators. Its factor bound may grow with the number of
cells, as HFA3--4 quantify.

Cancellation of the cell average, the Lipschitz response, and the two
tails give the SAME-OCCUPATION estimate

\[
 \begin{aligned}
 \left|E\int_0^{\tau-h_0}\int
           (k-k^{\rm fin})H_I(t,Z_t,w)\nu(dw)dt\right|
 &\le C_{h_0,\delta,T_*}
       \{r^{2-\sigma}+R^{-\sigma}
                              +\mathrm{mesh}\,r^{-\sigma}\}.
 \end{aligned}                                         \tag{FBC24}
\]

For the annular term subtract H at a representative of each signed
cell; evenness makes the quotient convention harmless. Since
`nu(r<=|w|<=R)<=C r^(-sigma)`, its total error is the displayed one.
The small- and large-mark terms follow directly from the centered
response bounds. Parameters can be chosen sequentially to make this
error arbitrarily small.

However, under the actual law in FBC21 the compensator is STILL k,
not k^fin. Consequently HFA/PEA cannot be applied to that actual
occupation merely because FBC24 is small. Constructing another actual
law with k^fin, or coupling one to the original, changes its occupation
and need not preserve the common tag/profile fidelity. Finite-measure
mark approximation alone does not pay that change. EAO already
obstructs upgrading general finite-measure approximation to the
critical whole-scale coefficient entropy norm; FBC24 makes no such
upgrade.

Thus the fixed-buffer excess need not have visibly infinite mark
complexity in the smooth test itself. The unresolved mechanism can
remain in how the original microscopic rows produced its actual
occupation. This is the precise point at which a factorized-law
regularity argument would need additional mathematics.

## FBC8. Current mathematical endpoint and sources

FBC21 proves that CTE leaves a genuine bounded smooth-test obstruction
on a limiting actual kinetic law with its conserved spatial tag. The
strong coefficient weight, posterior terminal limit, and entropy
selector all survive. Nothing in this compactness passage forces the
remaining integral to be nonpositive. Small original U-curvature does
not identify the generator on the different smooth additive test u.

Exact sources:

- CTE, `defect_chronological_terminal_entropy_excision.md`, frozen
  `b5aaf6ee0ede260003cdbc462d053ac17ff187f6`, with independent audit
  `comm_audit_chronological_terminal_entropy_excision.md`, frozen
  `757e90143d123f5e06de7a2032813c2476b95f8b`.
- MRP, `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
  frozen `24bf43568433987c8b6f000bae1ca60d227d8b25`, and OLU,
  `../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
  frozen `dff516979027fa63cb85d0d789f7e5fd17514f06`: actual tagged
  path/control compactness and the precise spatial-tag conclusion.
- BOR, `root_backward_original_law_reference.md`, frozen
  `cd1e99a4e8b648b3cf5dd735635c72c5d169aec9`: weak-star reference
  controls and the strong-weight selection passage. FBC spells out
  their application with the MOVING selected posterior terminal data.
- HSE6 already states the optional branchwise selector and its exact
  cross-label cancellation identity; it is not a new result of FBC.
- HFA, `../../hilbert_factorization_adjoint_entropy_20261027a.md`, frozen
  `c925537ab77f4b2a0c4c42ca44f89dcf37324e93`, and PEA,
  `../2026-10-29-window/root_factorized_power_occupation.md`, frozen
  `6b070a27abe74cc07f319026ce1036ddfd7f0b54`, fully read: their
  coefficient factor bounds and actual-law hypotheses remain required.
- EAO, `../2026-10-28-window/entropy_approximation_fixed_prior_obstruction.md`,
  frozen `aa55a7459f3161cd6230aaaa4715a997ac9aaad7`, fully read: a
  fixed-prior finite-measure approximation does not supply the critical
  logarithmic remainder norm. Its auxiliary obstruction is not a
  target counterexample.

The unrestricted exact target and the fixed deadline are unchanged.
