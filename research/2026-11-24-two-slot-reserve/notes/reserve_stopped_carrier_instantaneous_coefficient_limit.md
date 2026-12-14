# A small stopped-carrier coefficient needs information beyond one time slice

Date: 24 November 2026 UTC. Author: /root/two_slot_reserve.
Identifier: **SCI38**.
Status: scoped instantaneous obstruction, including an actual stopped-law
initial derivative. Original source feasibility is realized at the initial
finite prior only. No genuine native entrance history or globally feasible
original profile is constructed.

## 1. Precisely which proposed implication is tested

SKM38, `reserve_stopped_carrier_killing_and_native_fine_scale.md`, blob
`044261889bbbe58b7f541ae43a11b56d286ec9c1`, gives a conditional closing
criterion for a stopped one-hot Moreau gap: a relative current coefficient
gamma with k gamma tending to zero, together with its other explicitly
listed hypotheses. This note tests whether such a coefficient follows
solely from instantaneous source feasibility, small own heights, and a
small true death rate.

It does not. This is a direct adaptation of corrected WSC38/WSF38,
blobs `5377f66336968d157aa9082a33ba8b4ff422d45b` and
`a4ab8458980a328d6cdc93c33a30e5801e9eabe8`, with two useful distinctions:
the prior is now the actual tagged survivor prior, so no carrier fixed
point is needed; and its true initial killing measure can be made
arbitrarily small. The exact WCM38 insertion functions are still used.

## 2. The central-screen input also permits fixed large k

Fix 0<sigma<1, physical direction Lh=(h,0), and Gamma=pI. Use the
binary four-atom block of BTS38, blob
`ca092a81452f55442423ef22fa781121cb8b96a4`: rare color0 at (0,2)
of mass w=1/k; color1 at (0,0),(-1,0),(1,0), with masses
(1-w)/2,(1-w)/4,(1-w)/4.

Although BTS states k=p^(-a), inspection of its proof gives the
following additional regime: choose one sufficiently large finite k,
then let p decrease to zero. The estimates used there are only

    e_p=(w/u_c)^(1-p) exp[-2(1-p)]<=C/k,
    pk<=1,
    exp(C/(p k^2)) exp(-c/p)<=exp(-c/(2p)).          (C1)

For a fixed large k, the first holds for all sufficiently small p,
the second eventually holds, and the last follows by choosing k
large before p. All derivative losses are fixed powers of p and k
and are absorbed in the same exponential. Thus BTS's common-slot
whole-sheet oscillation remains O(k^(-2))+O(exp(-c/p)). Its full
absolute paired current remains O(k^(-2)+1/k) for sigma<1.

The rare scalar source is exactly s_p=1/(1+A_p), where

    A_p=int P^(1-p)(w K_r)^p,
    A_p -> A_k=w+(1-w)D_*,
    D_*=(1/2)exp(-2)+(1/2)exp(-5/2).                (C2)

The finite-mixture affinity calculation behind C2 is the same as
the rare-source calculation in SRO38: each Gaussian affinity has
mass mu_j^(1-p)w^p exp[-(1-p)|z_j-z_r|^2/2], and its peak tends
to z_j. Fixed distinct peaks have exponentially small intersections.
Here the fixed positive weights cause no additional exponential
loss. Write s_k=1/(1+A_k)>0.

At the central common source, and uniformly for h in [2,3],

    J_0(0,0) -> s_k^2 exp(-2),
    J_0(h,0) -> s_k^2 exp(-2) exp[-(h-1/2)].        (C3)

This follows by the exact same nearest-Gaussian calculation as WSC5.
The common insertion Phi_1 contains c(1-p)J_0 plus its own BTS test.
Choose fixed k large enough that its O(k^(-2)) complementary
oscillation is smaller than half the strict drop in C3. Then the
actual paired insertion curvature at the central source has a
negative fixed margin on [2,3].

The entire absolute paired norm is bounded uniformly as p decreases:
the rare primary estimate is C min(h^2/p,|h|,1), whose stable integral
is bounded for sigma<1, and BTS controls the complement. Thus, with
a_j(h)=delta_h^2 Phi_(i(j))(z_j)/2,

    sum_j mu_j int |a_j|nu_sigma<=C_sigma,
    sum_j mu_j int (a_j)_- nu_sigma>=d_sigma>0.       (C4)

Constants may depend on the now fixed k. A distant single-color atom
can balance both original cohorts at mass 1/2, exactly as in WSC;
choose its finite distance after p so that C4 loses only a fixed
fraction of its margin. The canonical whole-tail convergence used
there applies without change. No uniform native compact-support
claim is inferred from this balancing operation.

The gap satisfies 0<=Z<=U=M. It is also bounded below in this block:
the scalar common-slot influence is at least one by Young's inequality,
so Phi_1-1>=c(1-p)J_0 at the central atom. C3 gives a fixed positive
contribution to Z. This is the ACTUAL one-hot gap of the tagged prior.

## 3. Code the original source constraint without changing that prior

Choose a fixed finite ellipticity contrast using C4, as in WSC6,
so that the original-box minimizing row q_ref satisfies

    sum_j mu_j[I_ref,j+delta J_Phi,j]<=-4c_*<0.     (C5)

Freeze this tagged prior and its actual canonical Phi. Now let H
increase, put b_H=1-H^(-2), xi_H=H^(-5/2), and prescribe on every
own-color physical sheet

    v_i=b_H-xi_H Phi_i,  u_i=v_i^(1/alpha),
    Y u_i=-L_(q_ref)u_i+delta J_(u_i)-epsilon_H,
    epsilon_H=C/H.                                  (C6)

The other color is zero on that sheet. Smooth disjoint extensions
and legal finite time jets exist as in WSC. There is no Brouwer
step here: the tagged prior and Phi are independent of native
amplitudes in this stopped functional.

Use the FULL VSL selected source constraint at each prior source,
with F=alpha epsilon_H+eta_H and eta_H=xi_H^2. The exact reference
chain rule retains its original J and B terms. On each own sheet,
Delta v_i=-xi_H Delta Phi_i. The WSF calculation therefore gives,
for EVERY feasible row,

    I_q,j<=I_ref,j+delta J_Phi,j+o_H(1).             (C7)

The only forcing mismatch divided by xi_H is
(1-u_i^(alpha-1))epsilon_H/xi_H=O(H^(-1/2)).
Local Taylor births cost O(xi_H) after this division. Use true
receiving collars with R_H^(-sigma)=o(xi_H); their full source
error divided by xi_H also vanishes. The original far chain birth
is O(R_H^(-sigma)), not an invented local quadratic error.

Consequently sum_j mu_j I_q,j<=-2c_* for large H. This applies to
a raw maximizing row for the stopped tagged objective as well,
since it applies to every feasible row. Its target amplitudes are
constant one-hot values, so there is no native material derivative
to add to this insertion current.

## 4. Actual initial deaths do not pay that margin

Fix any height threshold 1<L<H/2. Since Phi_i is globally bounded
at fixed k, all the uncut own-sheet heights in C6 satisfy

    H(1-u_i)<=C H[H^(-2)+xi_H C_k]=o_H(1)<L/2.    (C8)

They are strictly below the stopping height, at every finite
receiving point on each uncut physical sheet. After the true
collars are inserted, the initial death rate is bounded by

    dot K(t_0)<=C R_H^(-sigma),
    sum_i int h_i d dot K_i<=C k R_H^(-sigma)=o(1). (C9)

These are true receiver-located deaths. There is no continuous
threshold crossing at the initial time because of the strict
height margin in C8.

For precision, a genuine physical process and stopping rule can
realize this initial derivative. First replace the row controls
by a finite symmetric annulus, including their actual tail errors
within the strict margins. Extend the finitely many source rows
by disjoint smooth phase bumps, retaining the constant full stable
background outside that annulus. The ordinary stable background
plus bounded annular thinning construction is a common tag-blind
Markov law. Start it from the displayed tagged prior and use the
smooth time jets and the actual first-height stopping rule.

The original source inequalities are asserted only at t_0 and
its finite prior, not on the later occupation support. This last
restriction is crucial. Nevertheless the weak killed law and its
true initial death measure are literal. Freezing the old optimal
output decision and its canonical source responses in the
variational formula gives an upper right derivative bounded by
the insertion current minus its nonnegative receiving death
price. Hence at fixed covariance

    D^+Z(t_0)<=-2c_*+o(1).                          (C10)

This one-sided variational inequality suffices; no differentiability
through newly created source points is assumed. A shrinking Gaussian
adds its nonpositive literal copy and cannot improve C10.

Normalize the observed age to tau_0=1. Any uniform instantaneous
comparison of the form SKM15, whose additional debit vanishes on
the listed native quantities, would therefore require gamma>=c_*
because Z<=M=1 and the true priced death rate C9 vanishes. In
particular a coefficient with k gamma tending to zero cannot be
deduced from those instantaneous premises, even with k fixed large.

The result does NOT exclude a relative or integrated estimate on
the genuine native fixed-horizon history. Constructing that history
would require global original source feasibility, the native
profile geometry and its entrances, and their parameter order.
Those are absent here. A constructive SKM argument must use such
additional temporal information rather than just a smaller version
of the already excluded pointwise source-current comparison.
