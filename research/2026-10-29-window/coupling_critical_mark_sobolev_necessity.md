# Sharpness of the critical mark norm for frozen equal shell coefficients

Date: 2026-10-30. Author: `/root/coupling`.
Status: complete frozen-coefficient necessity addendum; independent
audit requested. No actual phase-path necessity is claimed.

Exact source: CMS, `coupling_critical_mark_sobolev_entropy.md`,
Git blob `6eb65bf51ef6c5830d713226ca219a5dbd142e3f`.
The reciprocal formula and the entropy equivalences are those of REO,
`e14dfb936ab8fd0987671d4e1adad8a5cf880479`.

## CMN1. Exact statement

Fix 0<sigma<2, Q>2, M_j=M0 Q^j, a0>epsilon>0, and a bounded Borel
even profile 0<=rho<=1 supported in 1<=|u|<=2. Do not initially
assume a Sobolev norm. Set ALL frozen shell coefficients equal to one:

    a(z)=a0+epsilon sum_j rho(M_j z),
    q_r(z)=|1+z/r|^(sigma-1) a(rz/(r+z)),

where r is any fixed positive number, or ranges in a fixed positive
compact interval. Then the following conditions are equivalent:

1. rho belongs to H^(sigma/2)(R).
2. The small-mark integral of |q_r-a|^2 against |z|^(-1-sigma)dz
   is finite.
3. The small-mark Hellinger rate is finite.
4. Both full reciprocal relative-entropy rates are finite.

Finiteness for one allowed r already implies condition 1, hence
finiteness uniformly in r and the lattice scale by CMS. Constants in
the high-frequency lower comparison below may use the fixed first
retained scale. The upper bound remains lattice-uniform as in CMS.

## CMN2. Cross-shell disjointness and the Jacobian remainder

Choose a sufficiently small mark interval so that psi_r(z)=rz/(r+z)
is as close to z in relative size as needed. Since Q>2, choose the
relative error small enough that the enlarged shell intervals

    {rho(M_j z)!=0} union {rho(M_j psi_r(z))!=0}

are disjoint for distinct sufficiently fine j. This works separately
on positive and negative marks. They lie between fixed multiples
of 1/M_j whose ratio is strictly smaller than Q. All omitted finitely
many profiles contribute a bounded function supported away from zero
and hence an L2 function for the small-mark measure. They cannot
overlap arbitrarily fine shells near zero.

Write d(z)=a(psi_r(z))-a(z). Up to those finite harmless terms,
disjointness gives the exact square sum

    int |d|^2 nu
       =epsilon^2 sum_(j>=J)
          int |rho(M_j psi_r(z))-rho(M_j z)|^2 nu(dz).  (CMN2.1)

In particular this is a global row-difference calculation, not a sum
of individual costs that might cancel across shells.

On the small interval the Jacobian factor j_r(z)=|1+z/r|^(sigma-1)
is bounded and bounded away from zero, and

    q_r-a=j_r d+(j_r-1)a.

The second term is in L2(nu), since |j_r-1|<=C|z| and sigma<2.
Therefore q_r-a is in L2 exactly when d is. An L2 Jacobian remainder
cannot cancel a non-L2 profile sum.

## CMN3. A two-sided geometric Fourier multiplier

Put f(y)=rho(1/y), with value zero at y=0. Its support is contained
in 1/2<=|y|<=1. The exact substitution from CMS2 shows, for all
sufficiently fine shells,

    int |rho(M_j psi_r(z))-rho(M_j z)|^2 nu(dz)
       is comparable to
       M_j^sigma ||f(.+1/(M_j r))-f||_2^2.             (CMN3.1)

Both comparison directions hold: the exact transformed weight is
|y|^(sigma-1), bounded ABOVE AND BELOW by fixed positive constants
on the support of the difference for these small translations.
That support lies entirely in the image of the retained small-mark
region once j is large enough.

By Plancherel, the sum in CMN3.1 has multiplier

    S_r(xi)=sum_(j>=J) M_j^sigma
                          |exp(i xi/(M_j r))-1|^2.

CMS3 gives S_r(xi)<=C|xi|^sigma. Conversely, for |xi| sufficiently
large, choose the first index k>=J with M_k>=|xi|/r. Then
M_k<=Q|xi|/r, and for every j>=k the phase magnitude is at most one.
Using |exp(it)-1|^2>=c t^2 there gives

    S_r(xi)>=c xi^2 r^(-2) sum_(j>=k) M_j^(sigma-2)
             >=c' |xi|^sigma.                        (CMN3.2)

The negative power sigma-2 and the upper bound on M_k give the final
inequality. Low frequencies are harmless: f is in L2, and S_r is
bounded on each fixed frequency interval, directly from the same
geometric sum. Thus

    sum_(j>=J) M_j^sigma ||f(.+1/(M_jr))-f||_2^2<infinity
                   iff f belongs to H^(sigma/2)(R).

Inversion on these fixed annuli preserves that Sobolev class by the
Gagliardo comparison proved in CMS3. Hence it is equivalent to the
same condition on rho.

## CMN4. Entropy and the limitation to frozen coefficients

On small marks both rows lie between fixed positive constants. Their
square difference, squared square-root difference, and either relative-
entropy integrand are therefore comparable. Off zero, the pole and
Cauchy-tail entropy integrals are finite using only bounded positivity
of a, exactly as in REO2. CMN2--3 prove all claimed equivalences.

This necessity uses all frozen coefficients equal to one. It is not a
necessary condition for arbitrary coefficients c_j, which could vanish
or decay on selected shells. In particular it does not assert that
actual cosine phases visit a sufficient set of scales for a general
rough profile. RAD's actual-path argument for raw indicators is a
separate result with an additional uniform square-phase mechanism.
No singular occupation, sharp-family obstruction, or failure of the
classical target follows merely from this frozen criterion.
