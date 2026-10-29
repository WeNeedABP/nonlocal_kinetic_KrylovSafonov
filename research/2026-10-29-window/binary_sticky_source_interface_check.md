# Reverse-time sticky-particle input does not remove the crossing trace

Date: 29 October 2026. Author: `/root/binary_current`.
Status: source interface check plus an elementary countertest. No
pressureless-flow theorem is applied to the actual LSP law.

## Primary source inspected

Jabin and Rey, *Hydrodynamic limit of granular gases to pressureless
Euler in dimension 1*, arXiv:1602.09103v1 (29 February 2016),
https://arxiv.org/pdf/1602.09103, Sections 2.1--2.2 and Theorem 3.1.
The later publication is Quart. Appl. Math. 75 (2017), 155--179,
https://doi.org/10.1090/qam/1442; that published PDF was not retrieved
successfully in this check.

The inspected preprint treats the kinetic equation
`partial_t f+v partial_x f=-partial_vv m`, `m>=0`, but its general
limit theorem additionally requires a vanishing near-diagonal
relative-velocity trace, equation (3.1), and a logarithmic initial
pair-functional bound. These hypotheses are separate from the sign
of m and from monokineticity. The proof of Theorem 2.1 passes a
near-diagonal cutoff through a physical-time integral. That passage
must retain uniform integrability or an equivalent domination of the
trace measures; interpreting the displayed pointwise limsup alone
as such domination is unsafe. No conclusion about the paper's
granular-gas application is made here.

The abstract of Hynd--Kim, *Uniqueness of pressureless flow*,
arXiv:2610.11927 (8 October 2026), was located, but its PDF/HTML could
not be inspected. Its exact entropy hypothesis therefore remains
UNVERIFIED for this investigation; the abstract is not a theorem
interface certificate.

## Elementary reason the extra trace cannot be silently removed

On `0<t<2`, let

    f_t = (1/2) delta_(x=t-1,v=1)
                +(1/2) delta_(x=1-t,v=-1).

Each particle moves freely, so `partial_t f+v partial_x f=0`.
Every convex velocity entropy is conserved, and all moments are
bounded. The measure is monokinetic at every time except t=1.
Nevertheless the particles pass through each other. For t>1 their
velocity slope is `1/(t-1)`, which exceeds the sticky Oleinik bound
`1/t`. Thus all convex velocity-entropy equalities and almost-every-time
monokineticity alone do not select sticky motion.

For the one-sided crossing approximation

    L_(delta,k)(t)=(1/delta) integral_(x<y<x+delta)
                        (v-w)_+^k f_t(dx,dv) f_t(dy,dw),

direct substitution gives

    L_(delta,k)(t)=2^(k-2) delta^(-1)
                         1_(1-delta/2<t<1),

for sufficiently small delta. It converges pointwise to zero at
every t (the strict spatial inequality also excludes the collision
point itself), while

    integral_0^2 L_(delta,k)(t)dt = 2^(k-3).

The measures converge to a nonzero atom at t=1. This explicitly
identifies the difference between a pointwise trace value and the
time-integrated trace needed in the dispersive calculation.

## Consequence for the research route

Reversing time and velocity in a whole monokinetic actual martingale
law changes its positive velocity-entropy production into the
dissipative sign above. That sign alone does not establish the
required crossing-trace premise. The stable compensator and the
actual source may still supply a new argument, but they must be
used to rule out concentration of the cutoff trace; the quoted
pressureless-flow mechanism does not do that automatically.

This countertest has no stable noise and is not a counterexample to
the target or to any claimed actual-source theorem. It is a check
on a proposed theorem substitution.
