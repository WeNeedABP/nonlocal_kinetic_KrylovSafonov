# Independent audit of the linear order test

13 December 2026

**Verdict.** Pass for the new scalar argument, including equality in both sufficient conditions. The two moment inequalities and all four printed lower bounds for the squared gap were independently certified using rational arithmetic. The result gives no necessity statement or conclusion for arbitrary larger contrasts.

## Sources and scope

Git blob IDs below identify the reviewed files. Paths in the first six rows are relative to `research/2026-12-13-entropy/`.

| File | Git blob |
|---|---|
| `audit_packet.md`, including the original target | `b47231a90cc27e653d3a265100c17a6ccc27d939` |
| `proof/linear.tex` | `819313c3ddff8651f9e56a24ea11b173268f84e4` |
| `code/linear.py` | `47fcebc07a5314531a4aa187a04df14b919a9c03` |
| `code/linear.txt` | `e96c5fdcbfd7aa78f785afd680e30f9c2d8d2e3b` |
| `proof/newlower.md` [U] | `3d63269fce39d039c90091dcdf7895098827e1b3` |
| `proof/angular.tex` [G] | `6d688b91de4473423c3cf0d5f9c464cb9b2c4a36` |
| `research/2026-12-13-explicit/proof/pairing.tex`, theorem statement [P] | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| `work/linear_independent.py`, accompanying independent verifier | `936ef8b8c8da59b8e2143c929a647c2b69c7032b` |

I checked the new argument from the Gaussian contact inequalities through strict dissipation. I took as inputs the earlier PDE reduction and its hypotheses, the pairing theorem for small orders, and the Gaussian quadratic lemma in [G]. I checked how the projection and small-mark estimates are used. I did not recertify the harmonic computation in [G], the earlier PDE papers or the upper-order branch.

## Analytic check

* For $s\le1/4$ the ratio ceiling from [P] exceeds or equals $3/2+1/(2s)$ by $(1-4s)/(6s)$, and is at least $7/2$.
* In the asymmetric split, the squared response factor is $e^{-aU}$ for every $0<a<1$. The Gaussian projection changes only the integral with weight $t y^{-2-s}$. With the common normalization $s/\Gamma(1-s)$ the quadratic and remaining variance integrals are $s2^s$ and $2^{1+s}(2^s-1)/(1+s)-s2^s$. They give exactly the stated $F_u$. Combining the tangent bound with the tilted expectation leaves $\beta k S_s/\mathbb E U^s$.
* For $1/4\le s\le1/2$, $aj=s<1$ and $tF_u=aA/(1-s)$, hence $\beta=0$ identically. Inserting $t^{-s}$ gives the exponents $s$ on $F_u/a$ and $1-s$ on $A/(1-s)$. Both $A$ and $F_u$ are positive here.
* For the moment majorants, taking expectation with tilt $U/k$ converts the quotient $(1-e^{-bU})/(bU)$ to $(1-H(b))/(bk)$. Its lower bound yields precisely the claimed upper bounds on $S_{3/4}$ and $D$. The $S_{1/2}$ estimate follows from the maximum at $1/(2a)$. Convexity of $b\mapsto x^b$ gives the two affine upper interpolants, with nonnegative weights summing to one.
* For the last range write $h=1-s$, $w=ts\delta^h$, $p=u_1-u$ and $q=r(u_1)-r(u)$. Using $Q(z)\ge 2z^2-4z^3$, $T(z)\le 2z^4/3$ and the tilted bounds $3/4,11/5$ gives the pre-normalization saving $k\delta^h H_1(D)/h$. The normalized saving has the extra factor $1/\Gamma(2-s)\ge1$. When $H_1(D)<0$ one can use zero saving, so replacing the factor by one is valid in the bound in either case. Collecting the terms gives
  $$
  Y(D)=4h\beta M+[\beta(4s-3)-2wp]D
        +w\delta h\left(\frac{3p}{2-s}+\frac{22q\delta}{15(3-s)}\right).
  $$
  Positivity of the coefficient of $D$ is verified before replacing $D$ by $D_0$. On the other higher-order ranges the slope is zero or $\beta(4s-3)\ge0$. Only $Y(D_0)>0$ is needed to insert the upper bound for $1/\mathbb E U^s$ after this substitution.
* The Euler product tail costs at least $sk/18$ in the sum of omitted fractions. In the series for $-\log\Gamma(2-h)$, the quadratic and cubic coefficients are at most $-0.644/2$ and $-0.201/3$. The higher coefficients are negative. The independent script checks the required lower bounds on Euler's constant and the two power sums.

## Certificate checks

Running `python3 research/2026-12-13-entropy/code/linear.py` with assertions enabled reproduced the recorded output. The original moment polynomial is a valid lower bound. First replace $e^{ax}$ by $T_{12}(ax)$ against the nonnegative true bracket. Then replace $e^{-bx}$ by $T_{59}(-bx)$. The coefficient of the linear term in the bracket is $v$. The Bernstein conversion is correct, and the unnormalized midpoint sums at depth $i$ require precisely the shift $2^{284-i}$ before comparison. The code applies the shift before reversing the right-hand list. The tail is monotone since $a(9/8)^4>1$.

The original interval products enclose all four corners, and reciprocals use positive endpoints with opposite rounding directions. For the logarithm the tails are at most $2r^{2n+1}/(1-r^2)$ with $(n,r)=(30,1/2)$ or $(85,4/5)$. Both are below $10^{-14}$, as is $2\cdot 2^{-17}/17!$ for the exponential before squaring. The split bases multiply to $11$ and $1/40$ respectively. The integer grid covers all endpoints.

The independent verifier runs with `python3 work/linear_independent.py`. It imports no code or numerical results from the original script. It uses the printed lower bounds as stopping criteria for adaptive subdivision. For the powers it multiplies the difference by $x$ alone, substitutes $x=z^4$, and uses $T_{61}(-bx)$ below and $T_{14}(-ax)$ above. The resulting degree-244 polynomial on each of sixteen subintervals has nonnegative coefficients after $z=9(i+y/(1+y))/128$ and multiplication by $(1+y)^{244}$. The leading coefficient includes the right endpoint.

For the order bounds it uses closed dyadic enclosures with denominator $2^{96}$. For $N=2^{40}$ the inequalities $(1+x/N)^N\le e^x\le(1-x/N)^{-N}$ apply throughout the checked range. Binary scaling reduces the logarithm to $\log(n/d)$ with $1\le n/d\le2$. The series in $1-d/n$ has tail at most $2^{-64}$ after 64 terms. The verifier also uses the reciprocal form of each Euler factor, the uncancelled $t^{-s}$ at low orders and the collected expression for $Y$ above.

| Closed order range | Original lower gap | Independent lower gap | Independent cells |
|---|---:|---:|---:|
| $[1/4,1/2]$ | 0.20095625043346 | 0.201061277921 | 285 |
| $[1/2,3/4]$ | 0.05859654983444 | 0.058604038460 | 642 |
| $[3/4,153/200]$ | 0.02483098810700 | 0.024964582875 | 86 |
| $[153/200,1]$ | 0.02052128703201 | 0.020543273097 | 1316 |

The independent minimum cell width was $1/16000$. These are lower enclosures for $(1+4s/(1+s))^2-C_*$ and can differ between partitions.

## Conclusion

Only the scalar majorants are evaluated at $s=1$. At each fixed $s<1$, continuity permits $k<k_0$ close enough to retain strict slack, with the low-order cancellation preserved algebraically. Since $9-(1+1200/601)^2=7208/361201<1/50$, the estimates imply a strict bound by both $2s/(1+s)$ and $600/601$ for $\int P_a\,d\nu/I$ in the scalar range. Thus either ratio hypothesis makes $(R-1)\int P_a\,d\nu/I<1$, including equality in the hypothesis. The conclusion is conditional on the stated earlier inputs and is a sufficient range for the original problem.
