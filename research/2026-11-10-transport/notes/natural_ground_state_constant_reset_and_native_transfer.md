# A natural ground state gives a constant reset and preserves native smallness

Date: 2026-11-10 UTC. Author: `/root/repository_recovery`.
Abbreviation: **GSR**.
Status: **written auxiliary theorem and exact change of law; audit requested**.

This develops NRR's natural source as a positive ground-state transform.
The source becomes a constant-rate product reset. The transformed actual
cohort has a uniform velocity moment strictly above one, a linearly small
unweighted spatial Bayes risk after age integration, and no reaction term
in its spatial continuity equation. The original full future and its true
exit records are retained through an explicit bounded path likelihood.

This is not a target resolution. The transformed row is generally not
increment-even or globally stable-comparable. No original stable negative
square, original posterior, or classical PDE is transplanted without its
own identity. The remaining common spatial transport is still rough.

## 1. Fixed source and bounded ground-state potential

Use NRR1--3 and the given common original Hunt family
\(A_t=v\cdot\nabla_x+L_{q_t}\). Put \(m=d+\sigma>1\),

\[
 r(v)=c\langle v\rangle^{-m},\quad
 \kappa(v)=\varepsilon r(v),\quad
 Jf(x,v)=\kappa(v)\int r(y)f(x,y)\,dy,
\]

where this is a genuinely marked subchannel of the original full row.
Let

\[
 \mathcal V(t,x,v)=\frac{L_{q_t}\kappa(x,v)}{\kappa(v)},\quad
 |\mathcal V|\le C_\kappa,\quad
 a_*:=\int r\kappa>0,\quad
 r_*(v):=\frac{r(v)\kappa(v)}{a_*}.
 \tag{GSR1}
\]

The potential \(\mathcal V\) is distinct from every inherited native
work functional. The full-tail
estimate \(|L_q\kappa|\le C_\kappa\kappa\) is RPT4/NRR2.
The normalized receiver \(r_*\) has tail \(\langle v\rangle^{-2m}\).

For a fixed original starting state at time \(s\), the process

\[
 \mathscr M_c=
 \frac{\kappa(V_{s+c})}{\kappa(V_s)}
 \exp\left[-\int_0^c\mathcal V(s+r,Z_{s+r})\,dr\right]
 \tag{GSR2}
\]

is a true martingale on every finite prefix. The jump product formula
and \(A\kappa=\mathcal V\kappa\) give the local martingale property. For that
fixed starting state, \(0\le\mathscr M_c\le
\kappa_*e^{C_\kappa H}/\kappa(V_s)\) on \(c\le H\), proving true
martingality. This argument does not require a first velocity moment.

The resulting time-inhomogeneous common Markov family has generator

\[
 A_t^\kappa f=\kappa^{-1}A_t(\kappa f)-\mathcal V f.
 \tag{GSR3}
\]

The multiplicative likelihood in GSR2 factors at stopping times, so
the strong Markov property and common continuation for both immutable
tags persist. Paths remain the same càdlàg kinetic paths and
\(dX_t=V_tdt\). This changes their law, not their locations or exit
records. It is not a claim that an original solution solves the
transformed PDE.

## 2. Exact transformed jump kernel and its actual scope

The velocity jump kernel becomes

\[
 k^\kappa(t,x,v,w)
   =q(t,x,v,w)\frac{\kappa(v+w)}{\kappa(v)}\nu(dw),
 \qquad \nu(dw)=|w|^{-d-\sigma}dw.
 \tag{GSR4}
\]

In the usual small-mark compensated representation the velocity drift is

\[
 b^\kappa(t,x,v)
  =\int_{|w|\le1}wq(t,x,v,w)
       \left[\frac{\kappa(v+w)}{\kappa(v)}-1\right]\nu(dw).
 \tag{GSR5}
\]

The integral is absolutely convergent: bounded logarithmic derivatives
of the natural \(\kappa\) make its integrand at most
\(C|w|^2\nu(dw)\). Thus \(|b^\kappa|\le C\). On \(|w|\le1\),
bounded \(\nabla\log\kappa\) also gives

\[
 c\lambda\nu(dw)\le k^\kappa(t,x,v,w)
                  \le C\Lambda\nu(dw).
 \tag{GSR6}
\]

The total rate of marks larger than one is uniformly bounded. To see
this, use original increment evenness before the transform:

\[
 \begin{split}
 \int_{|w|>1}q\frac{\kappa(v+w)}{\kappa(v)}\nu(dw)
 &=\frac12\int_{|w|>1}q
       \frac{\kappa(v+w)+\kappa(v-w)}{\kappa(v)}\nu(dw)\\
 &\le\frac1{2\kappa(v)}\int q|\delta_w^2\kappa(v)|\nu(dw)
       +\Lambda\int_{|w|>1}\nu(dw)\le C.
 \end{split}
 \tag{GSR7}
\]

RPT's proof gives the absolute centered-difference bound used here.
Consequently, for every \(\delta>0\), the rate of \(|w|>\delta\)
jumps is uniformly finite, at most \(C(1+\delta^{-\sigma})\).

In contrast, the factor in GSR4 is generally not even in \(w\), and
its lower and upper comparisons with the full stable measure fail
uniformly at large marks. Neither GSR6 nor bounded drift restores the
original target's global increment-even class. This limitation rules
out automatic reuse of DCA8 or BPS18 for the transformed family.

The marked product gain itself transforms particularly simply:

\[
 \kappa(v)^{-1}J(\kappa f)(x,v)
      =\int r(y)\kappa(y)f(x,y)\,dy
      =a_*\int r_*(y)f(x,y)\,dy.
 \tag{GSR8}
\]

It is an actual constant-rate \(a_*\) reset with fixed receiver \(r_*\).
Its count process has deterministic compensator \(a_*dt\) and hence
the homogeneous Poisson waiting-time law relative to the past. This
does **not** make the subsequent unmarked trajectory independent of
the source times or source receivers; the coefficients still respond
to the actual state.

## 3. Product births make the entire path likelihood bounded

Use the actual DCA birth

\[
 B_s(dx,dv,di)=F_{s,i}(dx)r_0(v)\,dv,
 \qquad a<s<b,
\]

with the same observed birth coordinate \(s\). Set

\[
 a_0:=\int r_0(v)\kappa(v)\,dv>0,\qquad
 r_0^\kappa(v):=\frac{r_0(v)\kappa(v)}{a_0},\qquad
 B_s^\kappa=F_{s,i}r_0^\kappa.
 \tag{GSR9}
\]

This leaves the spatial birth measure and each tag mass unchanged.
Start the transformed family from \(B_s^\kappa\). Relative to the
original birth \(B_s\) followed by its complete original continuation,
the path likelihood up to elapsed age \(c\le H\) is

\[
 \boxed{\quad
 \frac{d\mathbb P^\kappa}{d\mathbb P}\bigg|_{\mathcal F_{s+c}}
   =\frac{\kappa(V_{s+c})}{a_0}
      \exp\left[-\int_0^c \mathcal V(s+r,Z_{s+r})\,dr\right]
   \le B_H:=\frac{\kappa_*}{a_0}e^{C_\kappa H}.
 \quad}
 \tag{GSR10}
\]

The initial \(\kappa(V_s)\) factors cancel exactly. The normalizer
\(a_0\) is fixed, common to the tags, and independent of \(s,x\).
This is why a genuine product birth, rather than an arbitrary incoming
prior, is used. The formula is valid fiberwise and after integrating
the finite birth measure in \(s,x,i\).

Every nonnegative measurable path functional \(\Psi\) on this fixed
prefix obeys

\[
 \mathbb E^\kappa\Psi\le B_H\mathbb E\Psi.
 \tag{GSR11}
\]

This includes true-exit indicators, stopped losses of the same native
classical profile, absolute ordinary transport work, and nonnegative
predictable jump-mark sums. Thus, by compensation, the corresponding
full receiving work under GSR4 is bounded by \(B_H\) times the same
original path/mark work. There is no count multiplier. The assertion
concerns the same explicitly specified nonnegative observable; it does
not identify the old and new ordinary posteriors or their generators.

## 4. The transformed cohort has its own ordinary posterior budget

Let \(M_c\) be DCA's finite actual cohort, and let \(M_c^\kappa\)
be the transformed cohort just constructed. Both retain \(s\) and the
same tag. Let \(b_c\) and \(b_c^\kappa\) denote their respective
ordinary posteriors. Testing the new risk with the old estimator and
using GSR10 gives

\[
 r(M_c^\kappa)
 \le\int|i-b_c(s,x,v)|^2\,dM_c^\kappa
 \le B_H r(M_c)\le4B_H D.
 \tag{GSR12}
\]

The middle estimator is used only for this inequality. All subsequent
posterior and receiving identities use \(b^\kappa\), the new law's
own conditional mean.

OPRT's receiving-trace proof applies to the transformed common family
with one explicit adjustment of its stated hypothesis: replace a
pointwise globally bounded stable density by GSR7's uniformly finite
rate on every mark cutoff \(|w|>\delta\). This is sufficient for every
use of the original upper bound in OPRT14--20. In detail, finite cutoff
counts permit enumeration by stopping times and dominated convergence
of the future posterior averages at those jumps. The same finite
weighted sum of receiving measures constructs one trace. The reverse
martingale partition identity bounds the sum of posterior jump squares
by the risk increase. Predictable compensation gives the incoming
trace, and monotone convergence removes the cutoff. No lower bound or
evenness is used in those steps; OPRT already permits additional
continuous posterior variation.

It follows that \(b^{\kappa,\rm tr}\) is defined on all actual receiving
measures and, on the same buffered age prefix,

\[
 \boxed{\quad
 \int_0^H\int M_c^\kappa(ds,dx,dv)
      \int k^\kappa(s+c,x,v,w)
       |b_c^{\kappa,\rm tr}(s,x,v+w)-b_c^\kappa(s,x,v)|^2dc
 \le r(M_H^\kappa)-r(M_0^\kappa)\le4B_H D.
 \quad}
 \tag{GSR13}
\]

Here the inner integral is with respect to the measure in GSR4, not a
second hidden \(\nu\). The same bound applies to the single actual
constant reset in GSR8. A strict future buffer is retained exactly as
in OPRT/DCA.

## 5. Uniform moments and unweighted spatial fidelity

For every \(1<p\le m=d+\sigma\),

\[
 \boxed{\quad
 \sup_{0\le c\le H}\int |v|^p\,dM_c^\kappa
  \le\frac{e^{C_\kappa H}}{a_0}
         \sup_v |v|^p\kappa(v)\, M_0(1)<\infty.
 \quad}
 \tag{GSR14}
\]

This follows directly from the exact likelihood, before using an
original moment. Because \(m>1\) for every allowed dimension/order,
there is always a structural moment strictly above one. The endpoint
\(p=m\) is allowed by the supremum bound. In particular velocity fluxes
are absolutely integrable at every stable order.

Let \(m_c^\kappa=\pi_xM_c^\kappa\), retaining \(s,i\), and let
\(\beta_c^\kappa\) be its spatial posterior. For the genuine constant
reset, conditional variance gives

\[
 D_{\rm reset}^\kappa(c)
 \ge a_*\int M_c^\kappa
          |b_c^\kappa-\beta_c^\kappa|^2.
 \tag{GSR15}
\]

The remaining nonnegative term is the receiving-trace refit against
\(r_*\); it is not discarded from another ledger or counted twice.
The ordinary law of total variance and GSR12--13 imply

\[
 \boxed{\quad
 \int_0^H r(m_c^\kappa)\,dc
   \le4B_H(H+a_*^{-1})D.
 \quad}
 \tag{GSR16}
\]

This is the **unweighted** full spatial marginal, with linear native
error. It has neither a velocity-tail truncation nor a cutoff-dependent
source rate. The transformed product birth still has positive fixed
receiver \(r_0^\kappa\) and the original per-color spatial masses, so
the usual compact-output positive-copy coarse floor survives for this
own transformed cohort. Its proof uses those preserved birth masses
and the fixed receiver, not a global lower bound for GSR4.

## 6. A conservative two-color spatial continuity system

Define

\[
 F_{c,i}^\kappa(ds,dx)=\int v\,M_{c,i}^\kappa(ds,dx,dv),
 \quad F^\kappa=F_0^\kappa+F_1^\kappa,
\]

and

\[
 E_F^\kappa=F_1^\kappa-\beta_c^\kappa F^\kappa.
\]

Testing GSR3 against a spatial test gives exactly

\[
 \partial_cm_c^\kappa+\operatorname{div}_xF_c^\kappa=0,
 \qquad
 \partial_c(\beta_c^\kappa m_c^\kappa)
       +\operatorname{div}_x(\beta_c^\kappa F_c^\kappa)
       =-\operatorname{div}_xE_F^\kappa.
 \tag{GSR17}
\]

There is no relative reaction term. All measures and products are
legitimate: \(F^\kappa\ll m^\kappa\) and GSR14 supplies its first
moment. These are distributional equations, not differentiated
equations for a rough \(\beta\).

Choose \(p=\min(2,m)>1\), so \(p'=p/(p-1)\ge2\). Conditional
projection gives
\(E_F^\kappa=\int v(b^\kappa-\beta^\kappa)M_c^\kappa\).
Hölder on the complete age/phase measure, using
\(|b^\kappa-\beta^\kappa|^{p'}\le|b^\kappa-\beta^\kappa|^2\),
GSR14 and GSR15, yields

\[
 \boxed{\quad
 \int_0^H\|E_F^\kappa(c)\|_{\rm TV}\,dc
       \le C D^{1-1/p}.
 \quad}
 \tag{GSR18}
\]

This is the unweighted conservative counterpart of CFR. As in CFR,
it does not control the common rough velocity \(F^\kappa/m^\kappa\)
after a fine spatial copy. No renormalization theorem is inserted.

## 7. Source-record comparison has no event-count loss

Let \(\widehat Q^\kappa\) be the transformed transition killed at its
next constant reset. Its survival probability is exactly
\(e^{-a_*h}\). Thus
\(Q^{\kappa,\rm res}_{t,t+h}:=e^{a_*h}\widehat Q^\kappa_{t,t+h}\)
is the conservative unmarked continuation. It retains all other
originally transformed jumps; it is not free flight.

For original birth receiver \(\eta\), put
\(a_\eta=\int\eta\kappa\) and \(\eta^\kappa=\eta\kappa/a_\eta\).
Let \(\mathcal R_{t,h}^{\eta}\) be NRR's original spatial next-source
density and \(\mathcal R_{t,h}^{\kappa,\eta^\kappa}\) the transformed
one. The likelihood identity before the next source gives, as
inequalities of spatial measures,

\[
 \boxed{\quad
 \frac{a_\eta}{a_*}e^{-C_\kappa h}
      \mathcal R_{t,h}^{\kappa,\eta^\kappa}(x,dy)
 \le\mathcal R_{t,h}^{\eta}(x,dy)
 \le\frac{a_\eta}{a_*}e^{C_\kappa h}
      \mathcal R_{t,h}^{\kappa,\eta^\kappa}(x,dy).
 \quad}
 \tag{GSR19}
\]

Indeed the original left-hand measure before rewriting is
\(a_\eta\mathbb E^\kappa[e^{\int_t^{t+h}\mathcal V};
 S>t+h,X_{t+h}\in dy]\), whereas the transformed next-source
density is \(a_*\mathbb P^\kappa(S>t+h,X_{t+h}\in dy)\).
For a subsequent original source birth, \(\eta=r\), so
\(a_\eta=a_*\) and \(\eta^\kappa=r_*\).

Composing any number \(n\) of actual source legs of total age at most
\(H\) therefore yields the comparison factor

\[
 (a_0/a_*)e^{-C_\kappa H}
 \quad\hbox{and}\quad
 (a_0/a_*)e^{C_\kappa H},
 \tag{GSR20}
\]

with no factor raised to \(n\). This comparison concerns the spatial
source records with their actual times and any preceding source ages
retained. The receiver at the final record is separately \(r\) or
\(r_*\), respectively. The true no-further-source terminal phase is
still retained and obeys the path likelihood GSR10; it is not merged
into one atom.

## 8. Exact remaining task and provenance

The source chain can now be studied in a common law with a constant
reset clock, fixed fast receiver, bounded compensated drift, uniformly
stable small marks, bounded large-mark rate, and a uniform velocity
moment above one. It also retains the same native near-bit structure,
its own full receiving posterior energy, linear unweighted spatial
fidelity, and a conservative spatial continuity equation.

A spatial communication theorem for this **specific transformed
family**, or a bound on its complete common transport action, would
advance the original problem through GSR10 and GSR19. None is proved
here. In particular, the remaining unmarked continuation still has
arbitrary state dependence. A general theorem for all bounded-drift,
locally stable kernels is a separate assertion, not an input.

Exact sources read:

- NRR, `notes/natural_source_age_rectangles_and_count_free_native_bit.md`,
  initial blob `9e74d22d92bacdc822a9cd8c2d6000fe2b79df67`.
- RPT, `research/2026-11-09-signed-current/notes/refreshed_product_risk_relative_collision_and_transport_ledger.md`,
  blob `5aacd0b9148bc27869f1a364911f2effb49a4aeb`, and its audit
  `native_audit_refreshed_product_risk.md`, blob
  `3637061424e3d03b9d75c192cb5279fc5689d13f`.
- OPRT, `research/2026-11-09-signed-current/notes/ordinary_posterior_cadlag_receiving_trace.md`,
  blob `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`, and its audit
  `root_audit_ordinary_posterior_receiving_trace.md`, blob
  `f8ebd377492dce6dd5eddc03628be838bda30ab3`, both read in full.
  GSR13 states the exact finite-cutoff-rate extension needed here.
- DCA, `research/2026-11-09-signed-current/notes/deterministic_first_source_ages_and_paid_copy_faces.md`,
  blob `e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646`, for the original
  fixed-cohort risk and product birth.
- CFR, `research/2026-11-09-signed-current/notes/native_small_colored_flux_and_reaction_defects.md`,
  blob `02185e35f4e597933a3e33d227b5e1d211bf8cdb`, and its audit
  `coefficient_audit_native_colored_flux_reaction.md`, blob
  `96bb8d101faac683cf653bb767d07dfc297a841b`; only the directly
  reconstructed Hölder argument is used for GSR18.

Provenance: the parent and author independently identified the natural
ground-state transform while reviewing NRR. The parent supplied the
explicit moment bound GSR14 and emphasized rebuilding the own-posterior
energy rather than transplanting the old posterior. The neighboring
BPS worker emphasized the loss of the original global even stable
class. Those points are retained explicitly above.
