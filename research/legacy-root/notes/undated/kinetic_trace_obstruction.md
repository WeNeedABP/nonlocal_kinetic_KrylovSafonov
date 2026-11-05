# Exact annular emission and failure of singular-part restriction

Written by `/root/profile_reviewer`, 2026-10-24.

Status: complete auxiliary calculation, reconstructed separately by the
child `/root/profile_reviewer/potential_static_check`. This is an exact
positive forward-equation example for a finite annular jump operator,
not a counterexample for the full stable lower bound. It strengthens one
diagnostic in MB2–MB3: an absolutely continuous kinetic component can
produce the entire singular annular-emission trace while the equation
holds for every smooth velocity test, not merely finitely many moments.

## KT1 — Precise diagnostic

Work in one space and one velocity dimension. Fix 0<sigma<2, c>0 and
r>0, and define the even finite jump density

\[
 j(w)=c|w|^{-1-\sigma}{\bf1}_{\{r<|w|<2r\}},
 \qquad
 q=\int j(w)dw
   ={2c\over\sigma}r^{-\sigma}(1-2^{-\sigma})>0.
 \tag{KT1.1}
\]

Let `J mu=j*_v mu` and

\[
 Q\varphi(v)=\int[\varphi(v+w)-\varphi(v)]j(w)dw,
 \qquad Q^*\mu=J\mu-q\mu.
\]

There is a positive probability-valued solution, with initial trace
delta_(0,0), of the exact kinetic equation

\[
 (\partial_t+v\partial_x)\mu=J\mu-q\mu
 \tag{KT1.2}
\]

whose projected spacetime singular part is

\[
 m_{\rm s}(dt,dx)=e^{-qt}dt\,\delta_0(dx),
 \qquad
 \mu_{\rm s}(dt,dx,dv)
     =e^{-qt}dt\,\delta_0(dx)\delta_0(dv).
 \tag{KT1.3}
\]

All remaining kinetic mass is jointly absolutely continuous in (x,v)
at every t>0. Nevertheless, writing that remaining part as f_ac,

\[
 (\partial_t+v\partial_x)f_{\rm ac}
 =e^{-qt}\delta_0(dx)j(v)dv
      +Jf_{\rm ac}-qf_{\rm ac}
 \tag{KT1.4}
\]

as distributions on t>0. The first term on the right is exactly the
positive annular emission from the singular monokinetic component.
Thus transport differentiation does not preserve the Lebesgue
decomposition in (t,x), even when all velocity tests are retained.

## KT2 — The explicit one-jump density and its singular trace

Construct the process literally: V is the compound Poisson process with
jump measure j(w)dw, starting at zero, and `X_t=integral_0^t V_s ds`.
The no-jump piece is

\[
 \mu_0(t)=e^{-qt}\delta_0(dx)\delta_0(dv).
\]

Exactly one jump, at time s in (0,t), with mark v, has joint measure
`e^(-qt) ds j(v)dv`. Its endpoint is `(x,v)=((t-s)v,v)`. Since the
mark is bounded away from zero, change of variables gives the positive
joint density

\[
 f_1(t,x,v)
 =e^{-qt}{j(v)\over|v|}
       {\bf1}_{\{0<x/v<t\}}.
 \tag{KT2.1}
\]

For fixed r this density is bounded, including near x=0. Its mass is
`qt e^(-qt)`, so its initial L1 trace is zero.

Here is the full distributional identity, with both velocity signs
included. For v!=0 put a=x/v and write the indicator as
`H(a)H(t-a)`. Since `v partial_x=partial_a`,

\[
 (\partial_t+\partial_a)[H(a)H(t-a)]
      =\delta_0(a)H(t-a).
\]

The boundary a=t cancels between the time and transport derivatives.
On t>0 the remaining term is delta_0(a). Using
`delta_0(x/v)=|v|delta_0(x)` and differentiating e^(-qt), one obtains

\[
 (\partial_t+v\partial_x+q)f_1
       =e^{-qt}\delta_0(dx)j(v)dv.
 \tag{KT2.2}
\]

The emission sign is positive for negative as well as positive v. For
example, when v<0 the indicator is that of `vt<x<0`; its transport
derivative has a positive trace at x=0 and the moving trace at x=vt is
cancelled by its time derivative.

Identity KT2.2 can equivalently be tested against any compactly
supported smooth function of (t,x,v). In particular it holds for all
smooth velocity tests simultaneously. A test supported away from v=0
does detect positive annular emission, but that emission is balanced
by this singular derivative of a positive, bounded, absolutely
continuous density. There is no contradiction.

## KT3 — The complete positive equation, not a one-jump approximation

Let `S_t` be free kinetic transport, the pushforward under
`(x,v) -> (x+tv,v)`. Define recursively

\[
 \mu_n(t)=\int_0^t e^{-q(t-s)}
                 S_{t-s}J\mu_{n-1}(s)\,ds,
 \qquad n\ge1.
 \tag{KT3.1}
\]

These are exactly the laws restricted to n jumps. Positivity and the
mass identity follow by induction:

\[
 \|\mu_n(t)\|=e^{-qt}{(qt)^n\over n!}.
 \tag{KT3.2}
\]

Each term has zero initial trace for n>=1 and satisfies

\[
 (\partial_t+v\partial_x+q)\mu_n=J\mu_{n-1}.
\]

The sum `mu=sum_(n>=0) mu_n` has mass one and solves KT1.2 with the
stated initial trace. The exchange of summation with compactly supported
smooth tests is justified by KT3.2 and boundedness of J on finite
measures, with norm q. Transport tests are bounded on their compact
velocity support. More generally bounded velocity tests with bounded
derivatives are also allowed when their transport pairing is
integrable; here bounded jump marks give finite moments of every order
on finite time intervals.

The first nonzero-jump piece is the joint density KT2.1. Velocity
convolution by j, free transport and time integration preserve joint
absolute continuity, so KT3.1 proves that every mu_n for n>=1 is
jointly absolutely continuous. Their positive sum is an L1 density
f_ac(t,x,v), of mass 1-e^(-qt). Therefore the projected singular part
is exactly KT1.3; no additional atom or singular continuous component
is hidden in the remainder.

Summing the equations for n>=1 gives KT1.4. Since J acts only on
velocity and is bounded on L1, `Jf_ac-qf_ac` is absolutely continuous
in (t,x,v). Consequently the singular part of `T f_ac` in the base
variables is exactly the positive measure
`e^(-qt)dt delta_0(dx)j(v)dv`.

For compatibility with the bounded-velocity setting of MI2, this process
may instead be killed upon leaving a bounded kinetic box containing
(0,0). Its no-jump component remains KT1.3. Every other killed endpoint
measure is dominated by the corresponding unrestricted absolutely
continuous component, and hence remains absolutely continuous. The
killed weak equation holds for all bounded smooth velocity tests, with
the usual finite exit measure. Thus imposing bounded pre-exit velocity
and retaining boundary terms does not remove this finite-annular
diagnostic.

## KT4 — Consequence for the proposed singular-component argument

For a monokinetic component `m_s(dt,dx)delta_(u(t,x))(dv)`, a fixed
annular channel emits a positive measure with an absolutely continuous
receiving velocity density at the same projected point. Positivity and
the full family of velocity tests do not by themselves imply that this
emission creates a projected singular component with nonzero conditional
variance. KT1–KT3 show exactly how the emission can instead be the
transport trace of projected absolutely continuous mass. Restricting
the full equation to the projected singular set while discarding
`T mu_ac` would give a false identity even in this elementary positive
Markov example.

This is stronger than the finite-moment examples in MB2–MB3 at that
specific interface: the entire annular kinetic equation is satisfied,
including tests supported away from every singular occupied velocity.
It is weaker in the diffusion hypothesis: j has no stable lower bound
at smaller increments or outside its annulus. It does not establish
that the full infinite-activity equation admits such a component.

The distinction is visible even in this example. The singular
occupation on [0,T] is `(1-e^(-qT))/q`. For a finite union of constant
annular channels, the same formula uses their total rate. If that
rate tends to infinity, the no-jump component disappears. A full-class
argument would have to control the corresponding distributional
exchange quantitatively across all scales, rather than infer its
absence from one fixed annular emission. No such scale-uniform control
is supplied here.

Two further limits remain separate:

1. Every fixed actual CB7 cutoff process already has absolutely
   continuous spacetime occupation by the last-proposed-jump argument.
   A putative nonzero singular component in the main problem therefore
   concerns a limiting weak law or an abstract forward solution. A
   pathwise or Palm argument for it must justify the actual limiting
   process and its compensator, rather than inherit them formally.
2. Even excluding singular weak limits would not alone prove uniform
   integrability of the original family. For example, on [0,1] the
   densities
   `f_n=n 1_(union_(k=0)^(n-1) [k/n,k/n+1/n^2])`
   have mass one, concentrate on sets of length 1/n, and converge weakly
   to Lebesgue measure by the Riemann-sum calculation. A separate
   quantitative bound or stronger compactness is still needed.

## Provenance and current conclusion

The source limitations were read in full at these workspace versions:

| Source | Blob | Use |
| --- | --- | --- |
| `moment_interaction.md` | `eac872ed9584705971170a3f79db6be08550a871` | MI2 monokinetic singular-part constraint; MI3 compression limitation |
| `moment_bridge.md` | `964c1de981eb600c2f4a7460fc57f02555db60d5` | MB1 actual-process scope, MB2–MB3 finite-moment obstruction, MB4 missing renormalization |
| `mathematical_research_goal.md` | `64805277286a091ae28f0cbea6b485e5fb8ce8d3` | Exact target and requirement for a concrete substantive probe |

The child reviewer separately checked the one-jump density, both signs
of the trace, its initial trace, the positive Duhamel series and exact
singular-part identification. The annular-emission setup and the two
scope cautions in KT4 were discussed with `/root/proof_route`, who is
investigating the complementary all-scale route. This note does not
claim a full-class exclusion theorem or a full-class counterexample.
