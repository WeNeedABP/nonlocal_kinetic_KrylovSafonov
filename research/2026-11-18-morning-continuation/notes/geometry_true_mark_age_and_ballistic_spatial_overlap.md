# A sharper spatial overlap exponent for a prescribed age after a true mark

18 November 2026. BAF29 v1. Auxiliary result. This is a statement about
the same two actual first-mark populations as FJR29, observed at a positive
age. It distinguishes that population from ordinary physical occupation.

## 1. A spatially matched ballistic pair inside the literal first-mark law

Assume FJR29 (source 33a3f27abac465cec076a5cf6e2ec80270629f65) and
a further physical-time buffer after its mark strip \([a,b]\).
Write \(\gamma=\sigma-\varepsilon>0\) for its SFB29 exponent,
\(p=1+1/\sigma\), and \(U=B_L(v_*)\) for its genuine receiving-velocity
ball. Write \(\tau_i\) for the true first tagged time in population \(i\).
For any small deterministic \(h>0\), let the actual aged record be
\((\tau_i+h,X^i_{\tau_i+h},V^i_{\tau_i+h})\) on
\(\{\tau_i\in[a,b]\}\), with the actual continuation after this mark.

For both colors FJR's **original unnormalized** records dominate
\[
    j e^{-\kappa t}\,dt\,\widehat\mu_{i,t}(dx)1_U(v')\,dv' ,
\]
where every small spatial cell of side comparable to \(l\) in the fixed
cube has \(\widehat\mu_{i,t}\)-mass at least \(c l^{d+\gamma}\).
Use cells of diameter at most \(Lh/4\) and comparable side length.
For each common cell, couple its two spatial restrictions by the
normalized product with the smaller mass as total weight, as in FJR.
Given such \(x_0,x_1\), take Lebesgue measure on \(B_{L/2}(v_*)\) for
\(v'_0\) and set
\[
    v'_1=v'_0+(x_0-x_1)/h,\qquad x_0+h v'_0=x_1+h v'_1.             \tag{1}
\]
The shifted velocity belongs to \(U\). For each pair of fixed positions
each of the two velocity marginals is an actual submeasure of
\(1_U(v')\,dv'\), by translation invariance. This remains true after
mixing over positions; \(v'_1\) need not be independent of \(x_0\) in
the joint measure. The two original marginals, including their common
physical time, remain dominated. Summing the cells gives mass at least
\(c h^\gamma\).

Now lift each postrecord to its *actual* subsequent evolution. Conditional
on its own record history, the full-row maximal inequality gives
\[
 {\mathbb P}\!\left(\sup_{0\le u\le h}|V_{\tau+u}-V_\tau|
                  \le C h^{1/\sigma}\mid{\cal F}_\tau\right)\ge 7/8 .
\]
This holds also for the regular conditional law of the future endpoint
and maximal increment given the record triple, by the tower property.
These are standard Borel observables, and the selected submarginals are
dominated by the true ones. Use the product of the two actual conditional
future laws given the record triples. The joint mass on which both bounds
hold is at least \(3/4\) of the selected mass. There,
\[
       |X^0_{\tau_0+h}-X^1_{\tau_1+h}|
                           \le 2C h^p .                              \tag{2}
\]
Both terminal velocities remain in a fixed compact, and the two physical
times are exactly equal. This neither freezes the intervening original
marks nor assigns a free-flight density to a terminal law. If native
validity boxes are used, the full prehistory, allowed postvelocity, and
the successful subsequent segment lie in a single fixed compact before
the classical box index tends to infinity.

Thus one joint submeasure of the two *actual* aged records has mass
\(c h^\gamma\) in (2). Multiplying each marginal by any endpoint ground
with positive infimum on the terminal compact preserves a constant
fraction of that mass. The same proof works uniformly for
\(h\le u\le2h\), coupling the same age \(u\) and the same first-tag time
within each pair.

## 2. Actual blurred output of the aged cohorts

Let a spatial observation density \(k\) satisfy \(k\ge k_0>0\) on
\(B_{1/2}\). Independent marginal smoothing at scale \(l=C_1 h^p\),
with \(C_1>16C\), transfers (2) to a common submeasure at exactly
equal spatial output: the two translated scaled copies of \(k\) have
an overlapping ball of radius \(l/4\) and hence common mass bounded
below by a fixed constant. Disintegrating this noise coupling over the
retained terminal records gives integrated common mass at least
\[
          c h^\gamma = c' l^{\gamma/p},
       \qquad {\gamma\over p}
             ={(\sigma-\varepsilon)\sigma\over 1+\sigma}.            \tag{3}
\]
The physical time coordinate has not been erased. In particular, for
any one measurable decoder on physical time and blurred position, the
two squared classification errors on these actual aged cohorts sum
to at least half the mass in (3). For their original spatial output,
the mean-square decoder increment under that observation noise costs
at least \(c l^{\gamma/p}-E_{0,h}\), where \(E_{0,h}\) is the same
decoder's unsmoothed error on the same cohorts, with constants adjusted
by the square inequality.

The cohort in (3) changes with the prescribed age \(h\). Neither
velocity equality nor raw phase closeness is claimed at that age.
Equation (1) may require a velocity difference of order one.

## 3. The physical-time and second-mark losses

If \(u\) is sampled uniformly on \([h,2h]\) after the same actual first
tag, write \(\mathcal C_{i,h}\) for the resulting physical-time/spatial
cohort measure. For every nonnegative test \(F(t,x)\),
\[
 \int F\,d\mathcal C_{i,h}
   ={1\over h}E_i\!\int_{\tau_i+h}^{\tau_i+2h}
           1_{\{\tau_i\in[a,b]\}} F(t,X^i_t)\,dt
    \le {1\over h}\int_{a+h}^{b+2h}E_i F(t,X^i_t)\,dt .            \tag{4}
\]
No assertion of pointwise domination by ordinary time is used for a
fixed age. The analogous inequality holds for the same nonnegative
endpoint ground. Equations (3) and (4) only produce an ordinary blurred
overlap \(c h^{1+\gamma}=c'l^{(1+\gamma)/p}\) by this transfer. Since
\(\gamma<\sigma\), \((1+\gamma)/p>\gamma\); this ordinary result is
weaker than the SFB29 direct ordinary bound. The improved exponent in
(3) belongs to the genuine time-stamped age cohort.

A second fixed-rate genuine reset in a window of length \(h\) similarly
has mean count \(O(h)\). It cannot simply be inserted to identify the
two terminal velocities at no cost. Balancing a narrower common first
velocity shift \(w_*\in[h^{1/\sigma},1]\) does not fix this scaling:
the first-cell supply from FJR is proportional to \((h w_*)^\gamma\).
An actual increment channel supported in a ball of radius \(O(w_*)\)
and having bounded density of order \(w_*^{-d-\sigma}\) has rate
\(O(w_*^{-\sigma})\). Even if its entire subsequent usable mass were
retained, the stage estimate formed by multiplying these two structural
budgets would have scale
\[
              (h w_*)^\gamma h w_*^{-\sigma}.
\]
For \(\gamma<\sigma\) this expression is largest at
\(w_*=h^{1/\sigma}\), giving \(h^{p\gamma}=l^\gamma\). This calculation
is about that particular product of sufficient budgets. It is not a
universal upper bound for all native couplings or all second-mark
channels. A target implication through (3) still needs a bound for the
same aged spatial decoder increment, or a way to retain its actual
population without the ordinary-time debit in (4).
