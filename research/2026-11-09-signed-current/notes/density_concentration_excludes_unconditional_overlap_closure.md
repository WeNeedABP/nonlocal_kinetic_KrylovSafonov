# Density concentration excludes an unconditional absolute-overlap closure

Date: 2026-11-09 UTC. Author: `/root`.
Abbreviation: DCO.
Status: **written method obstruction on actual kinetic laws; independent
audit requested. Not a counterexample to the target.**

The sublinear monomial in SLP has a useful native fine-face upper bound.
Its absolute size also detects concentration of the TOTAL density. The
second effect prevents an unconditional full-row current closure with
an identity fine observation and a corrected functional comparable to
that monomial. The construction below uses actual full-space kinetic
laws; it does not use an ill-defined velocity on a kinetic torus.

## 1. The exact inherited invariant input

Fix `d=1`, `0<sigma<2`, and `0<lambda<Lambda`. The finite-shell
construction in the inherited AUDIT, independently reconstructed in
this window, gives smooth periodic velocity rows

    q_N(v,w)=a+e sum_(j<=N)
        1_(1/n_j<=|w|<2/n_j) cos(n_j v),
    a=(lambda+Lambda)/2, e=(Lambda-lambda)/2,

with disjoint shells, and their invariant probability densities f_N
on the velocity circle of length `2pi`. All rows have the SAME full
stable bounds and are increment-even at their source. The frequencies
can be chosen so that `f_N(theta)dtheta` converges weakly to a
probability singular with respect to circle Lebesgue measure.

For every fixed `0<p<1`, it follows that

    int_0^(2pi) f_N(theta)^p dtheta ->0.             (DCO1)

Here is the needed implication, rather than an appeal to weak
concentration alone. For any small epsilon, choose an open U of
Lebesgue measure at most epsilon carrying more than `1-epsilon`
of the limiting probability. Portmanteau gives
`limsup int_(U^c) f_N<=epsilon`. Holder on U and on its complement
bounds the limsup in DCO1 by
`epsilon^(1-p)+(2pi)^(1-p) epsilon^p`. Send epsilon to zero.

The finite invariant input is
`research/2026-10-28/AUDIT.md`, blob
`f86094a120c644f80c6bcbe84bd4f91f9aacf408`, Sections 6.2--6.3.
Its present reconstruction is
`audits/root_audit_finite_shell_invariant_input.md`. No separate
singular martingale-selection or focal-time construction is needed
in the argument below.

## 2. Real velocity and a literal actual kinetic law

Choose a smooth nonnegative compactly supported function chi on R
such that

    sum_(k in Z) chi(theta+2pi k)=1.

For example, divide a compact bump whose translates cover R by the
positive periodic sum of its translates. Start the REAL velocity
with density

    p_(N,0)(v)=chi(v) f_N(v mod 2pi).

This is a compactly supported smooth probability density and has
circle projection f_N. Run the conservative real-line process with
row q_N and the full measure `|w|^(-1-sigma)dw`. For each fixed N,
an additive stable baseline and a bounded finite-rate positive
perturbation construct its Feller continuation. The smooth finite-row
coefficients cause no uniform-in-N regularity claim here.

The projected velocity generator is exactly the circle generator
from Section 1. Uniqueness of the finite-row process and invariance
therefore give, at EVERY physical time,

    Law(V_t mod 2pi)=f_N(theta)dtheta.              (DCO2)

Let X_0 have one fixed smooth compact probability density, independent
of the velocity, and set `X_t=X_0+int_0^t V_s ds` on the REAL line.
This is the actual kinetic law `X'=V` with the same original row.
The common initial compact velocity support and the uniform stable
upper bound give, for each finite T and each `0<beta<min(1,sigma)`,
uniform beta moments of the path suprema of V and X on `[0,T]`.

The full phase law has a density P_N(t,x,v). Indeed velocity absolute
continuity is preserved by its additive stable baseline and bounded
finite-rate perturbation; conditioning on the velocity path leaves a
translate of the smooth X_0 density. Only absolute continuity, not a
uniform density norm, is needed below.

Assign an independent fair immutable bit I at time zero. The two
colored laws are exactly `P_(N,0)=P_(N,1)=P_N/2` at every time,
before and after any tag-blind copy. Their quadratic Bayes risk is
ALWAYS `1/4`. No native near-bit field or small native risk is present.

## 3. A uniformly vanishing fine absolute overlap

Use SLP's smooth probability reference omega, with its velocity
marginal `omega_v(v)=int omega(x,v)dx` proportional to
`<v>^(-k)`, where `k>1`. Its periodization is uniformly bounded:

    sup_theta sum_k omega_v(theta+2pi k)<infinity.

Fix `a,b>0`, `p=a+b<1`, and put

    E_N(t,0)=int omega^(1-p) P_(N,0)^a P_(N,1)^b
            =2^(-p) int omega^(1-p) P_N^p.          (DCO3)

Let p_N(t,v) be the actual velocity marginal. Holder first in x gives

    int omega(x,v)^(1-p) P_N(t,x,v)^p dx
                  <=omega_v(v)^(1-p) p_N(t,v)^p.

For almost every circle coordinate theta, DCO2 permits the
disintegration

    p_N(t,theta+2pi k)=f_N(theta)c_(N,t,k)(theta),
    c_(N,t,k)>=0, sum_k c_(N,t,k)=1.

Holder over the cell index then gives

    sum_k omega_v(theta+2pi k)^(1-p)c_(N,t,k)(theta)^p
             <=[sum_k omega_v(theta+2pi k)]^(1-p)<=C.

Consequently

    sup_(t>=0) E_N(t,0)<=C int f_N^p ->0.           (DCO4)

No stationary real-line probability is asserted: only the actual
circle projection is stationary. No spatial periodic boundary or
replacement of the physical velocity was introduced.

Let C_tau be the genuine positive additive kinetic convolution,
or another common full-phase approximation to the identity with
the same stated properties. Define E_N(t,tau) by DCO3 after copying.
For fixed N,t, L1 continuity of convolution and

    |r^p-s^p|<=|r-s|^p,
    int omega^(1-p)|P*C_tau-P|^p<=||P*C_tau-P||_1^p

show `E_N(t,tau)->E_N(t,0)`. Also `0<=E_N<=2^(-p)` by Holder.
Dominated convergence proves the corresponding physical-time fine
trace on every fixed finite strip. Thus the observed fine overlap
vanishes along N even though the original tag uncertainty stays
exactly one quarter.

## 4. A fixed positive genuine-copy overlap

Fix a positive copy age tau_* and a short physical strip `[0,t_0]`.
Uniform phase tightness from Section 2 gives a compact K carrying
at least half the actual phase mass, uniformly in N and that strip.
The genuine kinetic copy density is continuous and strictly positive.
On any fixed compact observed set O its minimum over `O-K` is
positive. Therefore `P_N*C_(tau_*)` has a uniform positive lower
bound on O. The reference weight is positive there, and hence

    inf_N int_0^(t_0) exp(-ct) E_N(t,tau_*)dt
                            >=e_*>0.               (DCO5)

This bound uses one initial strip only, so e_* is independent of a
subsequently selected larger physical horizon T.

## 5. The precise unconditional inequality that cannot hold

Suppose a proposed ALL-ROW current argument, with no native-field
premise, supplied a corrected uncertainty S_N with structural
constants and the following properties for every law above:

    S_N>=kappa E_N>=0, kappa>0,
    partial_tau S_N<=partial_t E_N+h(tau)E_N+eta_N,
    h>=0, int_0^(tau_*) h<infinity,                 (DCO6)

together with legitimate finite-age traces, vanishing averaged
positive eta_N on each fixed physical horizon, and

    liminf_(delta->0) int_0^T exp(-ct)S_N(t,delta)dt
          <=C int_0^T exp(-ct)E_N(t,0)dt.           (DCO7)

The constants kappa,C,h and the positive-age bound for E_N are
independent of N and of the subsequently chosen physical horizon.
This includes `S=E+Q`, `0<=Q<=C_0 E`, and also a signed correction
comparable to E with the displayed fine upper bound.

Average DCO6 with `exp(-ct)` in physical time. The exact physical
faces are

    exp(-cT)E_N(T,tau)-E_N(0,tau)+c Ebar_N(tau).

Discard only the favorable initial face. Since `Ebar<=Sbar/kappa`,
measure Gronwall gives

    Sbar_N(tau_*)
      <=exp[int_0^(tau_*) (h+c)/kappa]
        [C int_0^T exp(-ct)E_N(t,0)dt
           +averaged positive error
           +2^(-p) tau_* exp(-cT)].                (DCO8)

Choose one finite T so the last term, including its displayed
factor, is smaller than `kappa e_*/2`. Now send N to infinity.
DCO4 and the error hypothesis make the right side smaller than
`kappa e_*`, contradicting DCO5--6. This is the same four-face
argument as FPRC, with the explicitly weaker positivity condition
on S rather than a separate nonnegative potential.

## 6. Exact relevance and limitations

DCO excludes an unconditional bounded, absolute-overlap current
telescope with an identity fine observation for the unrestricted
radius-dependent row class. The finite coefficients are smooth in
the physical state; their common ellipticity bounds are fixed.

It does NOT exclude a bound using the genuine native folded field,
its curvature/transport budget or its constitutive relation to the
row. The present independent tags do not satisfy those small-error
premises. A potential whose fine upper bound uses true binary risk
but is NOT bounded by absolute E can also evade DCO7. Merely knowing
the general upper bound `E<=Risk^min(a,b)` does not impose DCO7 on
every conceivable potential.

The fixed pure-vertical Student fine observation in SLP/LCP is also
outside this obstruction: it smooths the concentrating velocity
law before the spatial copy age is removed. Its remaining mixed
transport and spatial-boundary obligations are not resolved here.

No bounded classical solution violating the repository target is
constructed, and no native kinetic communication claim is refuted.
The point is to identify the additional structure that a successful
sublinear-overlap current must use rather than lose in its algebra.

Frozen companion inputs:

- SLP `7879700e381e7b3ac2a2572ad3c697e79888163c`.
- FPRC `69127e75d8c458e52af236d9be511b51efe55ca8`.
- CTJ `fc1c2b70cc772bb32d4d8de868738af9bc837bd2`.
- Inherited finite invariant input identified in Section 1; the
  separate current-window reconstruction is the supporting audit.
