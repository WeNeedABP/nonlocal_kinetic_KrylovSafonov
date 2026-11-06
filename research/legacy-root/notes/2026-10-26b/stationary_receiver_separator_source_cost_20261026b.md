# Stationary colors separating the concentrated receiver pay a large source

Date: 2026-10-26. Author: `/root/entropy_flux/tube_adjoint`.
The mixing-time/Dynkin source-cost test was proposed by `/root/entropy_flux`.
Status: auxiliary consequence of the BEO/ASB mixing construction,
self-checked; independent audit pending.

This explains a specific limitation of the receiving-law obstruction.
Smooth stationary velocity colors can separate its bounded initial
receiver from its concentrated later phase law, but their original PDE
source necessarily diverges. It does not exclude nonstationary choices
or provide a complete obstruction to constructing a target counterexample.

## SSC1. Smooth phase separators exist

Use the circle invariant probabilities mu_N, small sets E_N, and the
fixed smooth real receiving initial density H0 from
`actual_source_boundary_exit_obstruction_20261026b.md`, ASB1. The IM2
estimates give Haar(E_N)->0 and mu_N(E_N)->1. For every sufficiently
large N choose a smooth circle function g_N, with 0<=g_N<=1, such that

    integral g_N dH_circle>=7/8,
    integral g_N dmu_N<=1/8.                        (SSC1.1)

To obtain it, approximate 1_(E_N) in L1(H_circle+mu_N) by smooth functions
e_N with 0<=e_N<=1, and set g_N=1-e_N. Both measures have smooth finite
densities for this fixed N, so ordinary circle convolution approximates
the indicator in the required L1 norms. Select its smoothing scale
after N. No derivative bound uniform in N is claimed or needed.

For this fixed smooth periodic g_N, microscopic averaging gives

    integral_R H0(v)g_N(v/epsilon)dv
                    -> integral g_N dH_circle  as epsilon->0.

For example approximate g_N uniformly by a trigonometric polynomial;
all its nonzero Fourier modes integrate to zero in the limit against
the fixed integrable smooth H0. Thus the ASB choice of epsilon_N may
be decreased further, preserving every earlier concentration estimate,
so that

    E_(H0) g_N(Z_0/epsilon_N)>=3/4.                 (SSC1.2)

Also require 2pi epsilon_N<2. All choices are permitted N-dependent
microperiod choices; the original ellipticity tuple remains fixed.

## SSC2. The actual base generator has size at least c epsilon_N^-sigma

Let gamma>0 be the N-independent circle reset/mixing rate in ASB1.
Set C_mix=log(16)/gamma and t_N=C_mix epsilon_N^sigma. At this actual
base-process time the rescaled phase law is within 1/8 in total
variation of mu_N, regardless of its initial phase law. Therefore

    E_(H0) g_N(Z_(t_N)/epsilon_N)<=1/8+1/8=1/4.

Write G_N(v)=g_N(v/epsilon_N), and let L_N,epsilon denote the full
original BASE velocity generator k_(N,epsilon_N). Dynkin's formula
for the bounded smooth periodic test G_N gives

    E G_N(Z_(t_N))-E G_N(Z_0)
       =E integral_0^(t_N) L_N,epsilon G_N(Z_s)ds.

For each fixed N all derivatives of G_N are bounded, so its full stable
generator is bounded and this identity is legitimate. By SSC1.2 the
left side is at most -1/2. Hence

    ||L_N,epsilon G_N||infinity
       >=1/(2t_N)
       =[1/(2C_mix)] epsilon_N^(-sigma).           (SSC2.1)

This is a quantitative lower bound on the full generator, not merely
an unbounded pointwise derivative at the initial time. It uses the
actual finite-shell base process and its exact phase mixing.

## SSC3. The stationary original kinetic source diverges

Consider the smooth bounded stationary velocity field

    f_N(t,x,v)=G_N(v).

For the SAME original target-admissible kernel
K_N(v,v+w)=a(v)k_(N,epsilon_N)(v,w), its exact kinetic PDE source is

    h_N(t,x,v)=-a(v)L_N,epsilon G_N(v).              (SSC3.1)

The base generator applied to G_N is periodic with period 2pi epsilon_N.
Since that period is less than 2, every phase occurs inside |v|<1.
The continuous periodic generator attains its maximum magnitude there
or arbitrarily close to it. As a(v)>=1/8, SSC2.1 implies

    ||h_N||_(L-infinity(Q))
       >=[1/(16C_mix)] epsilon_N^(-sigma) ->infinity. (SSC3.2)

Meanwhile 0<=f_N<=1 and these colors have a fixed gap between the
bounded initial receiver and its microscopic invariant phase law.
These unit-amplitude separators do not have the uniformly small source
budget needed to supply opposite near-extremal colors in ASB. Source
blow-up alone does not analyze their normalized Holder ratio; no such
target-counterexample conclusion is claimed. This calculation concerns
these stationary separators only. It does not claim that every possible
nonstationary solution-specific color has this source cost, nor does it
establish the unrestricted Holder estimate.
